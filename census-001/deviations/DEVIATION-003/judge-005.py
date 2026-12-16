#!/usr/bin/env python3
"""Draft census judge (judge-005 r2). No decoder source is imported by this harness.
Normal mode assembles and runs the public RTL simulator. --vcd/--pads grades a
retained capture instead. --dry-run never submits a request. --plan-only runs no
tools. Each invocation needs a new output directory; all failures are retained.
"""
import argparse
import datetime
import signal
import bisect
import csv
import hashlib
import json
import math
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import time
from fractions import Fraction

ROOT = Path(__file__).resolve().parents[1]
DRAFTS = ROOT.parents[1]/'drafts'
QUEUE = DRAFTS/'sigrok-queue'
QUEUE_INPUTS = QUEUE/'census-inputs'
REPO = ROOT.parents[3]
DEFAULT_PUBLIC = DRAFTS/'public-tree-012/tree'
ALLOWED = re.compile(r'[A-Za-z0-9_.:=,/+-]+\Z')


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def write_json(path, obj):
    Path(path).write_text(json.dumps(obj, indent=2, sort_keys=True, allow_nan=False)+'\n')


def reject_constant(token):
    raise ValueError(f'non-finite JSON constant: {token}')


def within(path, base=ROOT):
    path = Path(path).resolve()
    if not path.is_relative_to(base.resolve()):
        raise ValueError(f'output outside permitted root: {path}')
    return path


class EmptyCapture(ValueError):
    """There is no observed digital interval to decode."""


def read_vcd(path):
    """Strict scalar digital VCD; fs/ps/ns/us/ms/s units, equal times settle."""
    text = Path(path).read_text()
    if not text.strip():raise EmptyCapture('empty VCD')
    match = re.search(r'\$timescale\s+(1|10|100)\s*(fs|ps|ns|us|ms|s)\s+\$end', text)
    if not match:
        raise ValueError('VCD needs explicit supported timescale')
    factor = int(match[1])*{'fs':1, 'ps':1000, 'ns':10**6, 'us':10**9, 'ms':10**12, 's':10**15}[match[2]]
    keys = {}; values = {}; now = -1; end = -1
    for line in text.splitlines():
        line = line.strip(); fields = line.split()
        if fields[:1] == ['$var']:
            if len(fields) != 6 or fields[2] != '1' or fields[3] in keys or fields[4] in values:
                raise ValueError('unique scalar wire declarations required')
            keys[fields[3]] = fields[4]; values[fields[4]] = {}
        elif line.startswith('#'):
            stamp = int(line[1:])*factor
            if stamp < now or stamp < 0:
                raise ValueError('VCD times decrease')
            now = stamp; end = stamp
        elif line and line[0] in '01xXzZ' and not line.startswith('$'):
            if line[1:] not in keys or now < 0 or line[0] not in '01':
                raise ValueError('uninitialized, unknown or undeclared VCD scalar')
            values[keys[line[1:]]][now] = int(line[0])
        elif line.startswith('b'):
            raise ValueError('vector VCD unsupported: export scalar pads')
    if not any(values.values()) or end <= 0:raise EmptyCapture('no observed VCD interval')
    if not values or end <= 0 or any(not v or min(v) != 0 for v in values.values()):
        raise ValueError('capture must initialize every signal at zero and have duration')
    clean = {}
    for name, data in values.items():
        edges = []
        for stamp, value in sorted(data.items()):
            if not edges or value != edges[-1][1]:
                edges.append((stamp, value))
        clean[name] = edges
    return end, clean


def pads_to_vcd(src, dst, pins, quantum_ns=1):
    """Read either public time_fs/uio/oe or persona t3 pad records.
    Preserve original duration; never append artificial samples for judging.
    The OUT value of a released pin in the compact public format is unobserved;
    use resolved UIO there only for the *enabled* drive check.
    """
    if quantum_ns not in (1,10,100,1000,10000,100000,1000000):raise ValueError('unsupported sample timebase')
    quantum_fs=quantum_ns*10**6
    scale=f'{quantum_ns}ns' if quantum_ns<1000 else (f'{quantum_ns//1000}us' if quantum_ns<1000000 else '1ms')
    with Path(src).open() as f:
        reader = csv.DictReader(f, delimiter='\t'); fields = set(reader.fieldnames or [])
        if not fields:raise EmptyCapture('empty pad capture')
        persona = {'t3','uio_in','uio_out','uio_oe'} <= fields
        compact = {'time_fs','uio','oe'} <= fields
        if not (persona or compact):
            raise ValueError('unsupported pad columns')
        events = {}; first = None; previous = -1
        for row in reader:
            if persona:
                # t3 is thirds of one ns; rounding to nearest fs costs <=1/3 fs.
                stamp = (int(row['t3'])*10**6+1)//3
                value, out, oe = (int(row[k]) for k in ('uio_in','uio_out','uio_oe'))
            else:
                stamp = int(row['time_fs']); value = out = int(row['uio'],16); oe = int(row['oe'],16)
            if stamp < previous or stamp < 0 or any(not 0 <= v < 256 for v in (value,out,oe)):
                raise ValueError('invalid pad row')
            previous = stamp
            if first is None: first = stamp
            levels = {}
            for name, pin in pins.items():
                if not isinstance(pin,int) or not 0 <= pin <= 7 or not re.fullmatch('[A-Za-z_][A-Za-z_0-9]*',name):
                    raise ValueError('public capture supports unique UIO pin indices 0..7')
                levels[name] = (value >> pin)&1
                levels[name+'_OE'] = (oe >> pin)&1
                levels[name+'_OUT'] = (out >> pin)&1
            if persona:
                for port in ['ui_in','uo_out','rst_n','ena','master_low']:
                    if port in row:
                        v = int(row[port]); n = 8 if port in ['ui_in','uo_out'] else 1
                        for bit in range(n): levels[port+str(bit)] = (v >> bit)&1
            events[stamp-first] = levels
    if len(events) < 2 or max(events) == 0:
        raise EmptyCapture('empty or zero-duration trace')
    names = list(next(iter(events.values())))
    keys = {name:f'w{i}' for i,name in enumerate(names)}
    with Path(dst).open('x') as f:
        f.write(f'$timescale {scale} $end\n$scope module pads $end\n')
        for name in names: f.write(f'$var wire 1 {keys[name]} {name} $end\n')
        f.write('$upscope $end\n$enddefinitions $end\n'); prior = {}
        for stamp, levels in events.items():
            # Retain end sentinel even when no level changes.
            f.write(f'#{(stamp+quantum_fs//2)//quantum_fs}\n')
            for name, v in levels.items():
                if prior.get(name) != v: f.write(f'{v}{keys[name]}\n')
            prior = levels
    return {'format':'persona' if persona else 'public-compact','origin_fs':first,
            'duration_fs':max(events),'rows':len(events),
            'released_out_observed':persona,'vcd_quantization_ns':quantum_ns,'rounding_max_error_ns':quantum_ns/2}


def at(edges, stamp):
    i = bisect.bisect_right(edges,(stamp,2))-1
    if i < 0: raise ValueError('signal not initialized')
    return edges[i][1]


def intervals(edges, end):
    return [(a,b,v) for (a,v),(b,_) in zip(edges,edges[1:]+[(end,0)]) if b>a]


def annotations(stdout, spec):
    got = []; prefix = spec['prefix']+': '
    for line in stdout.splitlines():
        if not line.strip(): continue
        if not line.startswith(prefix): raise ValueError(f'unexpected annotation: {line!r}')
        value = line[len(prefix):]
        if spec['encoding'] == 'hex-byte':
            if not re.fullmatch('[0-9A-Fa-f]{2}',value): raise ValueError(f'not a byte: {value!r}')
            got.append(int(value,16))
        elif spec['encoding'] == 'literal': got.append(value)
        else: raise ValueError('unknown annotation encoding')
    if not spec['expected']: raise ValueError('empty expected payload prohibited')
    return {'status':'PASS' if got == spec['expected'] else 'FAIL',
            'actual':got, 'expected':spec['expected'], 'annotation_count':len(got)}


def timing_fs(ns):
    # Convert finite JSON numbers without rounding a decimal boundary past an edge.
    if type(ns) is int:return ns*10**6
    if type(ns) is not float or not math.isfinite(ns):raise ValueError('expected finite nanoseconds')
    return Fraction(str(ns))*10**6


def timing_window(check, end):
    start = timing_fs(check.get('start_ns',0))
    finish = timing_fs(check['end_ns']) if 'end_ns' in check else end
    if not 0 <= start < finish <= end:raise ValueError('timing interval outside capture')
    return start, finish


def width_pair(low, high):
    lo,hi = timing_fs(low),timing_fs(high)
    if not 0 <= lo <= hi or hi <= 0:raise ValueError('invalid width bounds')
    return lo,hi


def width_bounds(check):
    if 'bounds_ns' not in check:
        width_pair(check.get('min_ns'),check.get('max_ns'))
        return None  # Keep the original scalar measurement and comparison.
    pairs = check['bounds_ns']
    if 'min_ns' in check or 'max_ns' in check or not isinstance(pairs,list) or not pairs:
        raise ValueError('bounds_ns must be a nonempty list and replaces min_ns and max_ns')
    bounds = []
    for pair in pairs:
        if not isinstance(pair,list) or len(pair)!=2:raise ValueError('expected [lo, hi] in bounds_ns')
        bounds.append(width_pair(*pair))
    return bounds


def period_wires(check, signals):
    if ('wire' in check) == ('wires' in check):raise ValueError('choose wire or wires')
    names = check['wires'] if 'wires' in check else [check['wire']]
    if (not isinstance(names,list) or ('wires' in check and len(names)<2) or
            any(not isinstance(n,str) or not n or n not in signals for n in names) or
            len(set(names)) != len(names)):
        raise ValueError('edge_period requires distinct captured wire names')
    return names


DESCRIPTIVE = {'kind','source','id','name','label','title','description','note','notes',
               'comment','comments','reason','rationale','reference','requirement','requirement_id',
               'metadata','units','citation'}
WINDOW = {'start_ns','end_ns','minimum_count'}
TIMING_FIELDS = {
    'uart_8n1': {'wire','baud','tolerance_percent'},
    'pulse_width': WINDOW | {'wire','level','min_ns','max_ns','bounds_ns'},
    'edge_period': WINDOW | {'wire','wires','edge_level','min_ns','max_ns'},
    'setup_hold': WINDOW | {'wire','data_wire','edge_level','setup_ns','hold_ns'},
}
DELAY_FIELDS = {'from_wire','from_level','to_wire','to_level'}
INTERVAL_COMMON = {'start_ns','end_ns','min_ns','max_ns','exact_count'}
INTERVAL_FIELDS = {
    'edge_delay': INTERVAL_COMMON | DELAY_FIELDS,
    'span': INTERVAL_COMMON | {'wires'},
}


def validate_interval(check, signals, end):
    kind = check['kind']
    required = INTERVAL_FIELDS[kind]
    missing = required - check.keys()
    unexpected = check.keys() - required - {'kind','source','note','reference'}
    if missing or unexpected:
        raise ValueError(f'{kind}: missing {sorted(missing)}, unsupported {sorted(unexpected)}')
    count = check['exact_count']
    if type(count) is not int or count < (2 if kind == 'span' else 1):
        raise ValueError(f'invalid exact_count for {kind}')
    if kind == 'span':
        names = check['wires']
        if not isinstance(names,list) or not names:raise ValueError('span requires a nonempty wire list')
    else:
        names = [check['from_wire'],check['to_wire']]
        a,b = check['from_level'],check['to_level']
        if type(a) is not int or a not in (0,1):raise ValueError('invalid from_level')
        if b != 'any' and (type(b) is not int or b not in (0,1)):raise ValueError('invalid to_level')
        # "any" includes the reference edge itself, so cannot specify the opposite level.
        if names[0] == names[1] and b in (a,'any'):raise ValueError('same wire requires opposite levels')
    if any(not isinstance(n,str) or not n or n not in signals for n in names):
        raise ValueError(f'{kind} requires captured wire names')
    if kind == 'span' and len(set(names)) != len(names):raise ValueError('duplicate span wire')
    start,finish = timing_window(check,end)
    return start,finish,width_pair(check['min_ns'],check['max_ns']),names


def validate_timing(check, signals, end):
    kind = check.get('kind')
    if not isinstance(kind,str):raise ValueError('expected timing kind')
    if kind in INTERVAL_FIELDS:return validate_interval(check,signals,end)
    if kind not in TIMING_FIELDS:raise ValueError(f'unsupported timing check {kind}')
    unexpected = check.keys() - DESCRIPTIVE - TIMING_FIELDS[kind]
    if unexpected:raise ValueError(f'unsupported fields for {kind}: {sorted(unexpected)}')
    count = check.get('minimum_count',1)
    if type(count) is not int or count < 1:raise ValueError('minimum_count must be a positive integer')
    if kind == 'edge_period':
        names = period_wires(check,signals)
    else:
        names = [check.get('wire')]
        if kind == 'setup_hold':names.append(check.get('data_wire'))
        if any(not isinstance(n,str) or not n or n not in signals for n in names):
            raise ValueError(f'{kind} requires captured wire names')
    if kind == 'uart_8n1':return 0,end,None,names
    level_key = 'level' if kind == 'pulse_width' else 'edge_level'
    level = check.get(level_key)
    if type(level) is not int or level not in (0,1):raise ValueError(f'invalid {level_key}')
    start,finish = timing_window(check,end)
    bounds = None
    if kind == 'setup_hold':
        for key in ('setup_ns','hold_ns'):
            if timing_fs(check.get(key)) < 0:raise ValueError(f'invalid {key}')
    else:
        bounds = width_bounds(check)
    return start,finish,bounds,names


def timing_scope(check, end, excluded):
    scope = {'start_ns':check.get('start_ns',0), 'end_ns':check.get('end_ns',end/10**6),
             'minimum_count':check.get('minimum_count',1), 'excluded':excluded}
    for key in ('wire','wires','data_wire','bounds_ns','min_ns','max_ns','setup_ns','hold_ns'):
        if key in check:scope[key] = check[key]
    return scope


def period_edges(check, signals, names, start, finish):
    # Count rejected physical edges first. Collapse only coincident in-window edges.
    excluded = 0
    selected = []
    for name in names:
        for t,v in signals[name][1:]:
            if v != check['edge_level']:continue
            if start<=t<=finish:selected.append(t)
            else:excluded += 1
    if 'wire' in check:return selected,excluded,0
    merged = sorted(set(selected))
    return merged,excluded,len(selected)-len(merged)


def measure_interval(check, signals, start, finish, bounds, names):
    kind = check['kind']
    lo,hi = bounds
    selected = []
    excluded = 0
    # Skip initial values. Only the measured transitions are windowed.
    level = check.get('to_level','any')
    for name in (names if kind == 'span' else names[1:]):
        for t,v in signals[name][1:]:
            if level != 'any' and v != level:continue
            if start <= t < finish:selected.append(t)
            else:excluded += 1
    scope = {k:check[k] for k in sorted(INTERVAL_FIELDS[kind])}
    scope.update(measured_count=len(selected),excluded=excluded)
    bad = []
    measured = []
    if len(selected) != check['exact_count']:
        bad.append(f"expected {check['exact_count']} edges, observed {len(selected)}")
    if kind == 'span':
        # Keep multiplicity across wires, including a zero span on coincident edges.
        if len(selected) >= 2:
            first,last = min(selected),max(selected)
            span = last-first
            measured.append({'first_ns':first/10**6,'last_ns':last/10**6,'span_ns':span/10**6})
            if not lo <= span <= hi:bad.append(f'span {span/10**6} ns out of bounds')
    else:
        # References can predate the window. A simultaneous reference wins.
        refs = [t for t,v in signals[names[0]][1:] if v == check['from_level']]
        delays = []
        for t in selected:
            i = bisect.bisect_right(refs,t) - 1
            row = {'from_ns':None,'to_ns':t/10**6,'delay_ns':None}
            measured.append(row)
            if i < 0:
                bad.append(f"no preceding reference edge for {row['to_ns']} ns")
                continue
            delay = t-refs[i]
            row.update(from_ns=refs[i]/10**6,delay_ns=delay/10**6)
            delays.append((delay,row))
            if not lo <= delay <= hi:
                bad.append(f"delay {row['delay_ns']} ns from {row['from_ns']} ns out of bounds")
        scope['min_delay'] = min(delays,key=lambda x:x[0])[1] if delays else None
        scope['max_delay'] = max(delays,key=lambda x:x[0])[1] if delays else None
    return {'kind':kind,'source':check.get('source'),'status':'FAIL' if bad else 'PASS',
            'failures':bad,'measurements':measured,'scope':scope}


def validate_drive_fields(task):
    if any((DELAY_FIELDS | {'exact_count'}) & c.keys() for c in task.get('drive_checks',[])):
        raise ValueError('interval fields on a drive check')


def timing_checks(end, signals, task):
    results = []; scopes = {}
    checks = task.get('timing_checks',[])
    # Validate the whole list before reading transitions, even on flat captures.
    validate_drive_fields(task)
    prepared = [validate_timing(check,signals,end) for check in checks]
    for check,(window_start,window_end,bounds,names) in zip(checks,prepared):
        if check['kind'] in INTERVAL_FIELDS:
            results.append(measure_interval(check,signals,window_start,window_end,bounds,names))
            continue
        source = check['source']; kind = check['kind']
        if kind != 'edge_period':
            wire = check['wire']; edges = signals[wire]
        excluded = 0
        bad = []; measured = []
        if kind == 'uart_8n1':
            baud = check['baud']; tol = Fraction(str(check['tolerance_percent']))/100
            cell = Fraction(10**15,baud); data = task['annotation']['expected']
            if task['annotation']['encoding'] != 'hex-byte': raise ValueError('UART needs byte payload')
            bits = [b for n in data for b in [0]+[(n>>i)&1 for i in range(8)]+[1]]
            # Exact visible run topology and its duration, from the declared message.
            wanted = []; value = 1
            for i, b in enumerate(bits):
                if b != value: wanted.append((i,b)); value = b
            actual = edges[1:]
            if edges[0][1] != 1 or not actual or actual[0][1] != 0:
                bad.append('missing idle-high then start falling edge')
            if [v for _,v in actual] != [v for _,v in wanted]:
                bad.append('visible transition topology differs from message')
            for i in range(min(len(actual),len(wanted))-1):
                actual_width = actual[i+1][0]-actual[i][0]
                cells = wanted[i+1][0]-wanted[i][0]; nominal = cell*cells
                error = abs(Fraction(actual_width)-nominal)/nominal
                measured.append({'transition':i,'cells':cells,'width_ns':actual_width/10**6,
                                 'error_percent':float(error*100)})
                if error > tol: bad.append(f'run {i}: {float(error*100):.6f}% outside {float(tol*100)}%')
            if actual:
                start = actual[0][0]; finish = start+cell*len(bits)
                scopes[wire] = (start,finish)
                stop_mid = start+cell*(len(bits)-Fraction(1,2))
                if end < finish: bad.append('capture ends before nominal final stop end')
                elif at(edges,stop_mid) != 1: bad.append('final stop center is low')
            if not measured: bad.append('zero measured intervals')
        elif kind in ('pulse_width','edge_period'):
            if kind == 'pulse_width':
                spans = []
                for a,b,v in intervals(edges,end):
                    if v==check['level'] and a>0 and b<end:
                        if window_start<=a and b<=window_end:spans.append((a,b))
                        else:excluded += 1
            else:
                es,excluded,collapsed = period_edges(check,signals,names,window_start,window_end)
                spans = list(zip(es,es[1:]))
            for a,b in spans:
                width = (b-a)/10**6; measured.append({'start_ns':a/10**6,'width_ns':width})
                if bounds is None:
                    ok = check['min_ns'] <= width <= check['max_ns']
                else:
                    match = next((i for i,(lo,hi) in enumerate(bounds) if lo<=b-a<=hi),None)
                    measured[-1]['matched_pair_index'] = match
                    ok = match is not None
                if not ok:bad.append(f'width {width} ns out of bounds')
            if len(spans)<check.get('minimum_count',1):bad.append('too few measured intervals')
        elif kind == 'setup_hold':
            data = signals[check['data_wire']]; ts = [t for t,_ in data[1:]]
            clocks = []
            for t,v in edges[1:]:
                if v==check['edge_level']:
                    if window_start<=t<=window_end:clocks.append(t)
                    else:excluded += 1
            for t in clocks:
                before=bisect.bisect_right(ts,t)-1;after=bisect.bisect_left(ts,t)
                setup=(t-ts[before])/10**6 if before>=0 else t/10**6
                hold=(ts[after]-t)/10**6 if after<len(ts) else (end-t)/10**6
                measured.append({'clock_ns':t/10**6,'setup_ns':setup,'hold_ns':hold})
                if setup<check['setup_ns'] or hold<check['hold_ns']:bad.append('setup/hold outside bounds')
            if not clocks:bad.append('zero clock edges')
            elif len(clocks)<check.get('minimum_count',1):bad.append('too few clock edges')
        else:raise ValueError(f'unsupported timing check {kind}')
        results.append({'kind':kind,'source':source,'status':'FAIL' if bad else 'PASS',
                        'failures':bad,'measurements':measured})
        if (check.keys() & {'start_ns','end_ns','bounds_ns','wires'} or
                (kind == 'setup_hold' and 'minimum_count' in check)):
            scope = timing_scope(check,end,excluded)
            if 'wires' in check:scope['merged_simultaneous'] = collapsed
            results[-1]['scope'] = scope
    return results, scopes


def drive_checks(end, signals, task, scopes):
    validate_drive_fields(task)
    results = []
    for check in task.get('drive_checks',[]):
        kind = check['kind']; wire = check['wire']; source = check['source']
        names = [wire,wire+'_OE',wire+'_OUT']
        if any(n not in signals for n in names):
            results.append({'kind':kind,'source':source,'status':'NOT RUN','reason':'capture lacks raw drive/OE data'});continue
        if check.get('scope') == 'uart_message':
            if wire not in scopes and len(signals[wire]) == 1 and any(
                    t['kind']=='uart_8n1' and t['wire']==wire for t in task.get('timing_checks',[])):
                results.append({'kind':kind,'source':source,'status':'NOT RUN','reason':'no UART message interval to check'});continue
            if wire not in scopes:raise ValueError('no UART interval for drive scope')
            start,finish = scopes[wire]
        else:
            start = check.get('start_ns',0)*10**6;finish = check.get('end_ns',end/10**6)*10**6
        if not 0 <= start < finish <= end:raise ValueError('drive interval outside capture')
        stamps = {start,finish}
        for name in names:stamps.update(t for t,_ in signals[name] if start<=t<finish)
        bad = [];count = 0
        for t in sorted(stamps):
            if t==finish:continue
            v,oe,out = [at(signals[n],t) for n in names];count+=1
            if kind=='push_pull':
                if oe!=1 or out!=v:bad.append({'time_ns':float(t/10**6),'level':v,'oe':oe,'out':out})
            elif kind=='open_drain':
                if (oe and out) or (v==0 and not oe) or (v==1 and oe):
                    bad.append({'time_ns':float(t/10**6),'level':v,'oe':oe,'out':out})
            else:raise ValueError(f'unsupported drive check {kind}')
        results.append({'kind':kind,'source':source,'status':'FAIL' if bad or not count else 'PASS',
                        'observations':count,'failures':bad})
    return results


STOP_PATH = REPO/'build/handoff/STOP-FOR-RESTART'

def check_stop(wall_deadline):
    if STOP_PATH.exists():raise RuntimeError('STOP-FOR-RESTART requested')
    if time.time() >= wall_deadline:raise RuntimeError('task wall deadline reached')


def run_command(argv, cwd, out, label, env, wall_deadline):
    check_stop(wall_deadline)
    start = time.time();code=None;reason=None;last_sample=0;sampled_peak_kib=0
    tool_bound=1800 if label=='simulate' else 120
    actual=list(argv)
    if label=='simulate':actual=['/usr/bin/time','-v','-o',str(out/'simulate.resources.txt')]+actual
    with (out/(label+'.stdout')).open('x') as stdout, (out/(label+'.stderr')).open('x') as stderr:
        proc=subprocess.Popen(actual,cwd=cwd,env=env,stdout=stdout,stderr=stderr,start_new_session=True)
        try:
            while proc.poll() is None:
                check_stop(wall_deadline)
                if time.time()-start>tool_bound:raise TimeoutError(f'{label} exceeded {tool_bound} s calibration tool bound')
                if label=='simulate' and time.time()-last_sample>=5:
                    last_sample=time.time();pending=[proc.pid];items=[]
                    while pending:
                        pid=pending.pop()
                        try:
                            base=Path('/proc')/str(pid)
                            pending.extend(int(x) for x in (base/'task'/str(pid)/'children').read_text().split())
                            status=(base/'status').read_text();rss=re.search(r'(?m)^VmRSS:\s+(\d+)',status)
                            stat=(base/'stat').read_text().rsplit(')',1)[1].split()
                            items.append({'pid':pid,'name':(base/'comm').read_text().strip(),'rss_kib':int(rss[1]) if rss else 0,'cpu_s':(int(stat[11])+int(stat[12]))/os.sysconf('SC_CLK_TCK'),'state':stat[0]})
                        except (OSError,ValueError,IndexError):pass
                    aggregate=sum(i['rss_kib'] for i in items);sampled_peak_kib=max(sampled_peak_kib,aggregate)
                    with (out/'simulate.samples.jsonl').open('a') as samples:
                        samples.write(json.dumps({'elapsed_s':time.time()-start,'aggregate_rss_kib':aggregate,'processes':items})+'\n')
                time.sleep(0.25)
            code=proc.returncode
        except BaseException as exc:
            reason=f'{type(exc).__name__}: {exc}'
            os.killpg(proc.pid,signal.SIGTERM)
            try:proc.wait(timeout=3)
            except subprocess.TimeoutExpired:
                os.killpg(proc.pid,signal.SIGKILL);proc.wait()
            code=124 if isinstance(exc,TimeoutError) else 130
        finally:
            write_json(out/(label+'.command.json'),{'argv':actual,'public_tool_argv':argv,'cwd':str(cwd),'exit':code,'wall_s':time.time()-start,'termination_reason':reason,'tool_bound_s':tool_bound,'sampled_peak_aggregate_rss_kib':sampled_peak_kib})
    if code:raise RuntimeError(f'{label} exited {code}: {reason or "tool failure"}')


def task_sources(task, public):
    refs = {}
    for c in task.get('timing_checks',[])+task.get('drive_checks',[]):
        if c.get('kind') in INTERVAL_FIELDS and 'source' not in c:continue
        ref = c['source']; p = Path(ref['path'])
        if not p.is_absolute():p = public/p
        p = p.resolve()
        if not p.is_relative_to(public) and not p.is_relative_to(ROOT):raise ValueError('source outside permitted trees')
        lines = p.read_text().splitlines(); n = ref['line']
        if not 1 <= n <= len(lines) or ref['quote'] not in lines[n-1]:raise ValueError(f'source quote/line mismatch: {p}:{n}')
        h = digest(p)
        if ref.get('sha256',h)!=h:raise ValueError('source hash mismatch')
        refs[str(p)] = h
    return refs


def file_hashes(out):
    return {str(p.relative_to(out)):digest(p) for p in sorted(out.rglob('*')) if p.is_file() and p.name!='verdict.json'}


def main(argv=None):
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('handin',type=Path,help='directory, with program.psa; read-only')
    ap.add_argument('task',type=Path,help='judge-side JSON task sheet')
    ap.add_argument('--out',type=Path,required=True)
    ap.add_argument('--public-tree',type=Path,default=DEFAULT_PUBLIC)
    ap.add_argument('--pads',type=Path);ap.add_argument('--vcd',type=Path)
    ap.add_argument('--dry-run',action='store_true');ap.add_argument('--plan-only',action='store_true')
    ap.add_argument('--submit-only',action='store_true');ap.add_argument('--queue-result',type=Path)
    ap.add_argument('--request-name');ap.add_argument('--wait-seconds',type=int,default=180)
    ap.add_argument('--wall-deadline-utc',required=True,type=datetime.datetime.fromisoformat)
    args=ap.parse_args(argv)
    if args.wall_deadline_utc.utcoffset() != datetime.timedelta(0):ap.error('wall deadline requires an explicit UTC offset')
    wall_deadline=args.wall_deadline_utc.timestamp()
    out=within(args.out);out.mkdir(parents=True,exist_ok=False)
    verdict={'status':'HARNESS FAULT','claim':'DRAFT transmit direction; retained capture or RTL only',
             'checks':{},'commands_not_run':[],'harness_sha256':digest(__file__),'wall_deadline_utc':args.wall_deadline_utc.isoformat()}
    code=2
    try:
        check_stop(wall_deadline)
        public=args.public_tree.resolve();task=json.loads(args.task.read_text(),parse_constant=reject_constant);write_json(out/'task.json',task)
        verdict['input_task_sha256']=digest(args.task);verdict['source_hashes']=task_sources(task,public)
        verdict['host_help']=task.get('host_help','UNCLASSIFIED')
        if task.get('schema')!='census-task-v1':raise ValueError('unsupported task schema')
        coverage=[]
        for category in ('timing','drive'):
            info=task.get('requirements',{}).get(category,{})
            state=info.get('status','UNKNOWN')
            if state=='APPLICABLE':
                if not task.get(category+'_checks'):raise ValueError(f'missing applicable {category} checks')
                coverage.append({'category':category,'status':'PASS','declaration':'APPLICABLE'})
            elif state=='NO_CITED_REQUIREMENT' and info.get('reason'):
                coverage.append({'category':category,'status':'PASS','declaration':state,'reason':info['reason']})
            elif state=='OUT_OF_SCOPE_CONTROL' and task.get('case_kind')=='CONTROL' and info.get('reason'):
                coverage.append({'category':category,'status':'PASS','declaration':state,'reason':info['reason']})
            else:coverage.append({'category':category,'status':'NOT RUN','declaration':state,'reason':info.get('reason','requirement unresolved')})
        verdict['checks']['requirement_coverage']=coverage
        if args.pads and args.vcd:raise ValueError('choose one retained capture format')
        handin=args.handin.resolve();source=handin/'program.psa'
        if any(p.is_symlink() for p in handin.rglob('*')):raise ValueError('hand-in symlinks prohibited')
        verdict['handin_hashes']={str(p.relative_to(handin)):digest(p) for p in sorted(handin.rglob('*')) if p.is_file()}
        prefix=out/'assembly/program';simout=out/'simulation'
        assemble=[sys.executable,str(public/'tools/assemble.py'),str(source),'--build','shuttle_8x4','--clock-hz','20000000','-o',str(prefix)]
        simulate=[sys.executable,str(public/'tools/simulate.py'),str(source),str(prefix)+'.frames.txt',str(simout),'--chip-clocks',str(task.get('chip_clocks',600000))]
        if not 1 <= task.get('chip_clocks',600000) <= 10000000:raise ValueError('chip_clocks outside public simulator bounds')
        plan={'assemble':assemble,'simulate':simulate,'public_tree':str(public),
              'mode':'retained-capture' if args.pads or args.vcd else 'RTL',
              'model_simulator':'NOT RUN: no executable model simulator is present in the supplied public tree'}
        verdict['evidence_mode']=plan['mode']
        write_json(out/'plan.json',plan)
        verdict['public_tool_hashes']={str(p.relative_to(public)):digest(p) for p in sorted(public.rglob('*')) if p.is_file() and p.suffix in ('.py','.json','.v','.sv') and '/build/' not in str(p.relative_to(public))}
        if args.plan_only:
            verdict['status']='NOT RUN';verdict['reason']='plan-only; no assembly, simulation or sigrok';code=0;return code
        if not args.pads and not args.vcd:
            (out/'assembly').mkdir();(out/'tmp').mkdir()
            env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1',TMPDIR=str(out/'tmp'),IHP_SRAM=str(public/'demos/personas/vendor-models'))
            run_command(assemble,public,out,'assemble',env,wall_deadline)
            run_command(simulate,public,out,'simulate',env,wall_deadline)
            srcpads=simout/'pads.tsv'
        else:srcpads=args.pads
        vcd=out/'pads.vcd'
        if args.vcd:
            shutil.copyfile(args.vcd,vcd);verdict['capture_input_sha256']=digest(args.vcd)
        else:
            verdict['capture_input_sha256']=digest(srcpads)
            verdict['conversion']=pads_to_vcd(srcpads,vcd,task['pins'],task.get('sample_timebase_ns',1))
            shutil.copyfile(srcpads,out/'input-pads.tsv')
        end,signals=read_vcd(vcd)
        declared_ns=task.get('sample_timebase_ns',1)
        unit=re.search(r'\$timescale\s+(1|10|100)\s*(fs|ps|ns|us|ms|s)\s+\$end',vcd.read_text())
        observed_fs=int(unit[1])*{'fs':1,'ps':1000,'ns':10**6,'us':10**9,'ms':10**12,'s':10**15}[unit[2]]
        if observed_fs!=declared_ns*10**6:raise ValueError('VCD unit differs from task sample timebase')
        if end//observed_fs>120000000:raise ValueError('capture exceeds 120 million declared samples; choose preregistered coarser timebase')
        # Preflight source/check support before submission; final UART timing uses
        # decoded bytes, so a different valid byte is a payload fault only.
        timings,scopes=timing_checks(end,signals,task)
        drives=drive_checks(end,signals,task,scopes)
        verdict['checks'].update(timing=timings,drive=drives)
        name=args.request_name or ('cprep2-'+out.name+'-'+str(time.time_ns()))
        if not re.fullmatch(r'cprep2-[A-Za-z0-9_.+-]+',name):raise ValueError('invalid request name')
        inbox=within(QUEUE_INPUTS/name,QUEUE_INPUTS)
        values={'IN':str((inbox/'pads.vcd').relative_to(DRAFTS)), 'P':task['decoder_spec']}
        if task.get('annotation_filter'):values['A']=task['annotation_filter']
        if any(not ALLOWED.fullmatch(v) or '..' in v.split('/') for v in values.values()):raise ValueError('request contains disallowed characters/path')
        request=''.join(k+'='+v+'\n' for k,v in values.items());(out/'request.req').write_text(request)
        verdict['request_name']=name
        if args.dry_run:
            verdict['status']='NOT RUN';verdict['reason']='dry-run; request written locally, not queued';code=0;return code
        requests=QUEUE/'requests';done=QUEUE/'done'/name
        if args.queue_result:
            done=args.queue_result.resolve()
            if not done.is_relative_to(DRAFTS/'sigrok-queue/done'):raise ValueError('result outside authorized queue')
            saved=(done/'request').read_text()
            saved_values=dict(line.split('=',1) for line in saved.splitlines())
            original=(DRAFTS/saved_values['IN']).resolve()
            if not (original.is_relative_to(QUEUE_INPUTS) or original.is_relative_to(DRAFTS/'sigrok-census-prep-001/calibration-002')):
                raise ValueError('cached VCD outside authorized input roots')
            if saved_values.get('P')!=values['P'] or saved_values.get('A','')!=values.get('A','') or digest(original)!=digest(vcd):raise ValueError('cached request options or VCD digest mismatch')
            request=saved
            verdict['queue_result_reused']=str(done)
            verdict['request_name']=done.name
        else:
            inbox.mkdir(parents=True,exist_ok=False)
            shutil.copyfile(vcd,inbox/'pads.vcd')
            shutil.copyfile(out/'request.req',inbox/'request.req')
            check_stop(wall_deadline)
            os.link(inbox/'request.req',requests/(name+'.req'))
        if args.submit_only:
            verdict['status']='NOT RUN';verdict['reason']='submitted; result pending';code=0;return code
        deadline=time.monotonic()+args.wait_seconds
        while not (done/'exit').is_file():
            check_stop(wall_deadline)
            if time.monotonic()>deadline:raise TimeoutError('queue result absent; request may finish later; do not resubmit')
            time.sleep(0.25)
        # Queue exit sentinel can appear before the other files; bounded wait.
        required=['stdout.txt','stderr.txt','exit','versions.txt','request']
        while not all((done/n).is_file() for n in required):
            check_stop(wall_deadline)
            if time.monotonic()>deadline:raise TimeoutError('queue incomplete result')
            time.sleep(0.1)
        check_stop(wall_deadline)
        result=out/'sigrok';result.mkdir()
        for n in required:shutil.copyfile(done/n,result/n)
        if (result/'request').read_text()!=request:raise ValueError('queue request binding mismatch')
        status=int((result/'exit').read_text().strip());verdict['sigrok_exit']=status
        if status:raise RuntimeError(f'sigrok exited {status}')
        versions=(result/'versions.txt').read_text()
        if not re.search(r'(?m)^sigrok-cli 0\.7\.2(?:$|[- ])',versions) or not re.search(r'(?m)^libsigrokdecode(?:4:amd64)? 0\.5\.3(?:$|[-/])',versions):raise ValueError('judge version mismatch')
        verdict['checks']['payload']=annotations((result/'stdout.txt').read_text(),task['annotation'])
        measured_task=dict(task,annotation=dict(task['annotation'],expected=verdict['checks']['payload']['actual']))
        timings,scopes=timing_checks(end,signals,measured_task)
        drives=drive_checks(end,signals,task,scopes)
        verdict['checks'].update(timing=timings,drive=drives)
        states=[verdict['checks']['payload']['status']]+[c['status'] for c in timings+drives+coverage]
        verdict['status']='FAIL' if 'FAIL' in states else ('NOT RUN' if 'NOT RUN' in states else 'PASS')
        if task.get('host_help') not in ['none-after-start','retained-waveform-control']:
            verdict['status']='NOT RUN';verdict['reason']='host help unclassified or assisted; separate result required'
        code=0 if verdict['status']=='PASS' else 1
    except EmptyCapture as exc:
        verdict['checks']['payload']=annotations('',task['annotation'])
        for category in ('timing','drive'):
            verdict['checks'][category]=[{'kind':c['kind'],'source':c.get('source'),'status':'NOT RUN','reason':str(exc)}
                                         for c in task.get(category+'_checks',[])]
        verdict['commands_not_run'].append('sigrok: no observed sample interval')
        verdict['status']='FAIL';verdict['reason']=str(exc);code=1
    except Exception as exc:
        verdict['error']=f'{type(exc).__name__}: {exc}'
    finally:
        verdict['intermediate_sha256']=file_hashes(out)
        write_json(out/'verdict.json',verdict)
        print(json.dumps({'status':verdict['status'],'verdict':str(out/'verdict.json'),'exit':code}))
    return code


if __name__=='__main__':sys.exit(main())
