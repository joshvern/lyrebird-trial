# Operator 2 draw runbook (prepared before the draw)

This file contains future commands only. None has been run for round 6732926.
The qualification in `qualification-001/` uses only rounds 1000000 and 1000001.

Operator: `census-operator-2-openai-codex`; model family/version: OpenAI Codex,
GPT-6 (as identified by this session's system/developer context). An exact backend
build ID is not exposed. A later session must disclose its actual model/version
and any change rather than claiming the identity of this session.

The scheduled round is 6732926, 2026-12-16 11:00:00 UTC. Receipt/timestamp-token,
push-time, four-hour lead-time, public commit and two-operator confirmation checks
are separate mandatory gates. They were NOT RUN in this tools-only task. Before
using a successful signature verification as a draw, complete those gates from
the actual archived receipts. This runbook grants no publication authority.

Use the unchanged qualified tools and pinned dependencies. Keep the pre-draw
ROOT/SHA256SUMS digest with the orchestrator's qualification record. No npm,
network or organizer verifier/draw implementation is needed. Do not rerun
qualify.py in place: its single-use output directory intentionally already exists.
A failure leaves the draw pending; keep every failed output and do not substitute
an adjacent round, endpoint, reconstructed response or different registration.

Archive filenames below use endpoint labels `api_drand_sh` and
`drand_cloudflare_com`. At draw time only, the later task supplies these four raw
files, preserved unchanged, under ROOT/archive/:

- CHAIN-api_drand_sh.json
- ROUND-6732926-api_drand_sh.json
- CHAIN-drand_cloudflare_com.json
- ROUND-6732926-drand_cloudflare_com.json

Keep fetch URL, HTTP metadata and UTC supplied with the archive alongside it.
These inputs have not been provided or inspected in this task. The pool is the
hash-checked byte-identical historical qualification snapshot, whose identity is
the registered pool; its role in the later shuffle does not use historical randomness.

Run the following exact command from the assigned ROOT at draw time. It verifies
the sealed manifest, invokes the same verifier options qualified on historical
rounds, retains each command/output, invokes shuffle.py independently for each
verified endpoint, checks complete agreement and exclusive-creates the operator
record. The qualified Node executable is used directly, avoiding a Volta lookup.
The script checks the UTC clock as a guard; the archived receipt evidence remains
the authority for public registration validity.

```bash
python3 -B - <<'PYDRAW'
from pathlib import Path
import hashlib
import json
import os
import subprocess
import sys
import time
from datetime import datetime, timezone

ROOT = Path('census-001/draw/op2')
os.chdir(ROOT)
NODE = '$NODE'
ROUND = 6732926
ROUND_UTC = 1797418800
CHAIN_HASH = '8990e7a9aaed2ffed73dbd7092123d6f289930540d7651336225dc172e51b2ce'
PUBLIC_KEY = '868f005eb8e6e4ca0a47c8a77ceaa5309a47978a7c71bc5cce96366b5d7a569937c529eeda66c7293784a9402801af31'
SCHEME = 'pedersen-bls-chained'
POOL_HASH = '0c97429c0bfc8a37ef47e5d6f13a12b3c95b97a273ee7cd487f4e7a5d746d038'
OPERATOR = 'census-operator-2-openai-codex'
MODEL = {'family': 'OpenAI Codex', 'version': 'GPT-6',
         'backend_build': 'not exposed by this session; confirm actual draw-session identity'}
ENDPOINTS = ('api_drand_sh', 'drand_cloudflare_com')
FORBIDDEN = {'custody', 'grades', 'nonces', 'stage', 'peer'}
PINNED = {
 'verify_round.mjs': 'b39dc891fb571c461902c13c23db7f5869f304e9584cf263f9fdb96ee275f6e6',
 'shuffle.py': 'e4acd600563a53d760b12e625e28582be5906ee2c4b659899c42e0d0b82dab39',
 'qualify.py': 'd99a1a5d3e8d78887524cfa1b225efbddc52b6254dbef699dac1425a6325927c',
 'LIBRARY-LOCK.json': 'ce755fb86bfb075e938c043fc6f0425e812a97b68988b8f82b0289a2b3e83a82',
}
def sha(raw):
    return hashlib.sha256(raw).hexdigest()
def save(path, value):
    with path.open('x') as f:
        json.dump(value, f, indent=2, sort_keys=True)
        f.write('\n')
def safe(path):
    path = Path(path)
    if FORBIDDEN.intersection(path.parts):
        raise RuntimeError('forbidden path')
    resolved = path.resolve()
    if FORBIDDEN.intersection(resolved.parts):
        raise RuntimeError('forbidden resolved path')
    return resolved

if time.time() < ROUND_UTC:
    raise RuntimeError('registered round has not occurred')
for name, expected in PINNED.items():
    if sha((ROOT/name).read_bytes()) != expected:
        raise RuntimeError('qualified source changed: ' + name)
if sha(Path(NODE).read_bytes()) != '3517c2df0b2f8cd7f422b4b8450ef81c6889f08eb03e281d6de9079b15e6a327':
    raise RuntimeError('qualified Node executable changed')
manifest = (ROOT/'SHA256SUMS').read_bytes()
for line in manifest.decode().splitlines():
    expected, name = line.split('  ', 1)
    path = safe(ROOT/name)
    if ROOT not in path.parents or sha(path.read_bytes()) != expected:
        raise RuntimeError('manifest mismatch: ' + name)

OUT = ROOT/'draw-6732926-op2'
OUT.mkdir(exist_ok=False)
save(OUT/'START.json', {'utc': datetime.now(timezone.utc).isoformat(),
     'operator_identity': OPERATOR, 'model': MODEL, 'cwd': str(ROOT),
     'qualified_manifest_sha256': sha(manifest), 'source_sha256': PINNED})
def run(label, argv):
    tick = time.perf_counter()
    began = datetime.now(timezone.utc).isoformat()
    save(OUT/(label+'.started.json'), {'argv': argv, 'cwd': str(ROOT),
         'environment': {}, 'utc_start': began})
    # Create output files before launching so partial logs survive interruptions.
    with (OUT/(label+'.stdout')).open('xb') as stdout:
        with (OUT/(label+'.stderr')).open('xb') as stderr:
            try:
                result = subprocess.run(argv, cwd=ROOT, env={}, stdout=stdout, stderr=stderr, timeout=30)
                exit_code = result.returncode
            except subprocess.TimeoutExpired:
                exit_code = 124
            except OSError as exc:
                stderr.write(str(exc).encode())
                exit_code = 127
    save(OUT/(label+'.command.json'), {'argv': argv, 'cwd': str(ROOT),
         'environment': {}, 'utc_start': began, 'exit_code': exit_code,
         'wall_seconds': time.perf_counter()-tick})
    if exit_code != 0:
        raise RuntimeError(label + ' failed; draw pending; retain logs')
    raw = (OUT/(label+'.stdout')).read_bytes()
    record = json.loads(raw)
    if record.get('verdict') != 'PASS':
        raise RuntimeError(label + ' missing PASS; draw pending')
    return record

verified = {}
shuffled = {}
input_hashes = {}
for endpoint in ENDPOINTS:
    chain = safe(ROOT/'archive'/('CHAIN-'+endpoint+'.json'))
    beacon = safe(ROOT/'archive'/('ROUND-6732926-'+endpoint+'.json'))
    chain_raw, round_raw = chain.read_bytes(), beacon.read_bytes()
    input_hashes[endpoint] = {'chain_info_path': str(chain), 'chain_info_sha256': sha(chain_raw),
        'round_response_path': str(beacon), 'round_response_sha256': sha(round_raw)}
    # Make exclusive-create raw copies for this operator's retained evidence.
    with (OUT/chain.name).open('xb') as f:
        f.write(chain_raw)
    with (OUT/beacon.name).open('xb') as f:
        f.write(round_raw)
    argv = [NODE, str(ROOT/'verify_round.mjs'), '--chain-info', str(chain),
        '--round-response', str(beacon), '--registered-chain-hash', CHAIN_HASH,
        '--registered-public-key', PUBLIC_KEY, '--registered-scheme', SCHEME,
        '--expected-round', '6732926']
    v = run('verify-'+endpoint, argv)
    for key in ('chain_info_sha256', 'round_response_sha256'):
        if v[key] != input_hashes[endpoint][key]:
            raise RuntimeError('verifier input hash mismatch')
    if v['verifier_sha256'] != PINNED['verify_round.mjs'] or v['round'] != ROUND:
        raise RuntimeError('verifier revision/round mismatch')
    verified[endpoint] = v
    shuffled[endpoint] = run('shuffle-'+endpoint, [sys.executable, '-B', str(ROOT/'shuffle.py'),
        '--randomness', v['randomness'], '--pool', str(ROOT/'qualification-001/inputs/POOL-FINAL.tsv'),
        '--registered-pool-digest', POOL_HASH])
    if chain.read_bytes() != chain_raw or beacon.read_bytes() != round_raw:
        raise RuntimeError('archived input changed during run')

a, b = ENDPOINTS
for key in ('round', 'signature', 'previous_signature', 'randomness', 'recomputed_chain_hash'):
    if verified[a][key] != verified[b][key]:
        raise RuntimeError('endpoint disagreement: ' + key)
for key in ('randomness', 'pool_sha256', 'seed', 'permutation', 'first_eight'):
    if shuffled[a][key] != shuffled[b][key]:
        raise RuntimeError('shuffle disagreement: ' + key)
if shuffled[a]['pool_count'] != 26 or len(set(shuffled[a]['permutation'])) != 26:
    raise RuntimeError('incomplete permutation')
for name, expected in PINNED.items():
    if sha((ROOT/name).read_bytes()) != expected:
        raise RuntimeError('qualified source changed during draw')
record = {'operator_identity': OPERATOR, 'model': MODEL, 'utc': datetime.now(timezone.utc).isoformat(),
 'round': ROUND, 'scheduled_round_utc': '2026-12-16T11:00:00Z',
 'registered_chain_hash': CHAIN_HASH, 'registered_public_key': PUBLIC_KEY, 'scheme': SCHEME,
 'qualified_manifest_sha256': sha(manifest), 'tool_sha256': PINNED,
 'library_file_hashes': json.loads((ROOT/'LIBRARY-LOCK.json').read_text()),
 'inputs': input_hashes, 'verdict_per_endpoint': {ep: verified[ep]['verdict'] for ep in ENDPOINTS},
 'verifier_records': verified, 'shuffle_records': shuffled,
 'randomness': verified[a]['randomness'], 'pool_sha256': POOL_HASH,
 'seed': shuffled[a]['seed'], 'permutation': shuffled[a]['permutation'],
 'first_eight': shuffled[a]['first_eight'],
 'raw_chain_bytes_identical': (OUT/'CHAIN-api_drand_sh.json').read_bytes() == (OUT/'CHAIN-drand_cloudflare_com.json').read_bytes(),
 'raw_round_bytes_identical': (OUT/'ROUND-6732926-api_drand_sh.json').read_bytes() == (OUT/'ROUND-6732926-drand_cloudflare_com.json').read_bytes(),
 'receipt_gate': 'separate mandatory archived-receipt confirmation; not established by this cryptographic record',
 'scope': 'operator cryptographic verification and independent permutation; no publication'}
save(OUT/'OPERATOR-2.json', record)
with (OUT/'SHA256SUMS').open('x') as f:
    for path in sorted(OUT.iterdir()):
        if path.is_file() and path.name != 'SHA256SUMS':
            f.write(sha(path.read_bytes())+'  '+path.name+'\n')
print(json.dumps({'operator_record': str(OUT/'OPERATOR-2.json'), 'verdict': 'PASS'}))
PYDRAW
```

The per-endpoint command JSON retains exact argv, cwd, an empty child environment,
exit and elapsed seconds. The verifier records retain its version and hash, actual
Node version/executable/hash, library tree and lockfile hashes, raw input hashes,
registration, authenticated randomness, predecessor and UTC. The operator record
adds model/version, both endpoint verdicts, complete library file maps, seed,
full 26-ID permutation, first eight IDs and UTC. Keep all files, including partial
failure logs. A cryptographic PASS alone does not establish receipt validity.

The embedded Python command has only been compiled for syntax in this task.
Its future-round execution and operator-record production are NOT RUN.
