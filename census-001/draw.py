#!/usr/bin/env python3
"""Census-001 registered draw, gated by the pinned offline drand verifier.

No network fetching. The registered round is 6732926. Verification reads exact raw
chain/round files; a claimed verification flag never substitutes for execution.
"""
import argparse
import csv
import hashlib
import io
import json
import re
import subprocess
import sys
from pathlib import Path

REGISTERED_ROUND = "6732926"
PUBLISHED_POOL_SHA256 = "0c97429c0bfc8a37ef47e5d6f13a12b3c95b97a273ee7cd487f4e7a5d746d038"
CHAIN = {
    "hash": "8990e7a9aaed2ffed73dbd7092123d6f289930540d7651336225dc172e51b2ce",
    "public_key": "868f005eb8e6e4ca0a47c8a77ceaa5309a47978a7c71bc5cce96366b5d7a569937c529eeda66c7293784a9402801af31",
    "schemeID": "pedersen-bls-chained",
    "period": 30,
    "genesis_time": 1595431050,
    "groupHash": "176f93498eac9ca337150b46d21dd58673ea4e3581185f869672e59fa4cb390a",
}
BLS_VERIFIER_BINDING = {
    "file": "drand_verify.py",
    "version": "census-drand-verify-1.0.0",
    "sha256": "b7e1e4fe6f78da653391730c1097cec9d071a37706fa2c1ccb8f5f76ff089765",
    "python_version": "3.12.13",
    "python_sha256": "9ed008e5a8685235361f0c53771b520ab082dd99a877ad2fd796a93fa4c0b488",
    "py_ecc_version": "8.0.0",
    "py_ecc_tree_sha256": "6b8a4002c04b5a897841f3ba4b8e6d8ea0148d48e8150fc0d78945d8c9e787d0",
}


def choose(ids, randomness_hex, pool_digest_hex):
    if ids != sorted(set(ids)): raise ValueError('pool IDs must be sorted and unique')
    if not re.fullmatch('[0-9a-f]{64}',randomness_hex) or not re.fullmatch('[0-9a-f]{64}',pool_digest_hex):
        raise ValueError('require canonical 32-byte hex values')
    if len(ids)<8:raise ValueError('pool smaller than eight')
    seed=hashlib.sha256(bytes.fromhex(randomness_hex)+bytes.fromhex(pool_digest_hex)).digest()
    counter=0;buffer=b''
    def word():
        nonlocal counter,buffer
        if len(buffer)<8:
            buffer+=hashlib.sha256(seed+counter.to_bytes(8,'big')).digest();counter+=1
        out=int.from_bytes(buffer[:8],'big');buffer=buffer[8:];return out
    a=list(ids)
    for i in range(len(a)-1,0,-1):
        n=i+1;limit=(1<<64)-((1<<64)%n)
        r=word()
        while r>=limit:r=word()
        j=r%n;a[i],a[j]=a[j],a[i]
    return {'seed_hex':seed.hex(),'shuffled_ids':a,'drawn_ids':a[:8]}


def registration_gate(round_number):
    if not re.fullmatch(r'[1-9][0-9]*', REGISTERED_ROUND):
        raise ValueError('ROUND_TBD: register one future round before publication')
    if round_number != int(REGISTERED_ROUND):
        raise ValueError('round differs from published registration')
    if BLS_VERIFIER_BINDING is None:
        raise ValueError('NOT RUN: no pinned, qualified drand BLS verifier; draw remains pending')


def strict_json(raw):
    def pairs(items):
        result = {}
        for key, value in items:
            if key in result:
                raise ValueError('duplicate JSON key')
            result[key] = value
        return result
    def nonfinite(value):
        raise ValueError('nonfinite JSON number')
    obj = json.loads(raw.decode('utf-8'), object_pairs_hook=pairs, parse_constant=nonfinite)
    if not isinstance(obj, dict):
        raise ValueError('JSON must be an object')
    return obj


def file_sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def bound_beacon(record, round_number, randomness, *, chain_path=None,
                 round_path=None, verifier_path=None, verifier_python=None):
    """Execute the qualified verifier; bind its result to exact input bytes."""
    registration_gate(round_number)
    if not re.fullmatch('[0-9a-f]{64}', randomness):
        raise ValueError('require canonical randomness')
    if chain_path is None or round_path is None:
        raise ValueError('exact raw chain-info and round-response files are required')
    verifier = Path(verifier_path) if verifier_path is not None else Path(__file__).with_name(BLS_VERIFIER_BINDING['file'])
    verifier = verifier.resolve()
    python = Path(verifier_python or sys.executable).absolute()
    if file_sha256(verifier) != BLS_VERIFIER_BINDING['sha256']:
        raise ValueError('verifier SHA-256 differs from registered binding')
    if file_sha256(python.resolve()) != BLS_VERIFIER_BINDING['python_sha256']:
        raise ValueError('verifier interpreter SHA-256 differs from registered binding')
    chain_path, round_path = Path(chain_path).resolve(), Path(round_path).resolve()
    chain_raw, round_raw = chain_path.read_bytes(), round_path.read_bytes()
    raw_hashes = {'chain_info_sha256': hashlib.sha256(chain_raw).hexdigest(),
                  'round_response_sha256': hashlib.sha256(round_raw).hexdigest()}
    if any(record.get(k) != v for k,v in raw_hashes.items()):
        raise ValueError('operator record does not bind exact raw chain/round bytes')
    operators = record.get('independent_operator_verifications', [])
    if not isinstance(operators,list) or len(operators) != 2 or any(not isinstance(x,str) or not x.strip() for x in operators) or operators[0].strip() == operators[1].strip():
        raise ValueError('require two distinct independent external verifications')
    # These names attest the separate human/operator checks. Cryptographic
    # acceptance below depends on the pinned executable, never on this assertion.
    chain, beacon = strict_json(chain_raw), strict_json(round_raw)
    if any(chain.get(k) != v for k,v in CHAIN.items()):
        raise ValueError('chain identity mismatch')
    if type(beacon.get('round')) is not int or beacon['round'] != round_number:
        raise ValueError('response round differs from published registration')
    argv = [str(python), '-I', '-B', str(verifier), '--chain-info', str(chain_path),
            '--round-response', str(round_path), '--registered-chain-hash', CHAIN['hash'],
            '--registered-public-key', CHAIN['public_key'], '--expected-round', str(round_number)]
    try:
        proc = subprocess.run(argv, capture_output=True, text=True, timeout=120, env={})
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise ValueError('verifier unavailable or timed out: '+str(exc)) from exc
    if proc.returncode != 0:
        raise ValueError('bound verifier rejected round (exit %d): %s' % (proc.returncode, proc.stderr.strip()))
    verified = strict_json(proc.stdout.encode('utf-8'))
    required = dict(status='PASS', verifier=BLS_VERIFIER_BINDING['version'],
        verifier_sha256=BLS_VERIFIER_BINDING['sha256'], registered_chain_hash=CHAIN['hash'],
        recomputed_chain_hash=CHAIN['hash'], registered_public_key=CHAIN['public_key'],
        scheme=CHAIN['schemeID'], round=round_number, randomness=randomness,
        py_ecc_version=BLS_VERIFIER_BINDING['py_ecc_version'],
        py_ecc_tree_sha256=BLS_VERIFIER_BINDING['py_ecc_tree_sha256'], **raw_hashes)
    if any(verified.get(k) != v for k,v in required.items()):
        raise ValueError('verifier result does not bind the requested raw round and registration')
    if file_sha256(verifier) != BLS_VERIFIER_BINDING['sha256'] or file_sha256(python.resolve()) != BLS_VERIFIER_BINDING['python_sha256']:
        raise ValueError('verifier or interpreter changed during verification')
    if file_sha256(chain_path) != raw_hashes['chain_info_sha256'] or file_sha256(round_path) != raw_hashes['round_response_sha256']:
        raise ValueError('raw beacon inputs changed during verification')
    return beacon, dict(argv=argv, exit_code=proc.returncode, result=verified,
        stdout_sha256=hashlib.sha256(proc.stdout.encode('utf-8')).hexdigest(),
        stderr_sha256=hashlib.sha256(proc.stderr.encode('utf-8')).hexdigest())


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('pool',type=Path)
    p.add_argument('--round',type=int,required=True)
    p.add_argument('--randomness',required=True)
    p.add_argument('--verified-beacon-record',type=Path,required=True)
    p.add_argument('--chain-info',type=Path,required=True)
    p.add_argument('--round-response',type=Path,required=True)
    p.add_argument('--verifier',type=Path,help='defaults to the pinned sibling drand_verify.py')
    p.add_argument('--verifier-python',type=Path,help='qualified interpreter; defaults to this interpreter')
    p.add_argument('--published-pool-sha256',required=True)
    p.add_argument('--out',type=Path,required=True)
    a=p.parse_args()
    registration_gate(a.round)
    raw=a.pool.read_bytes();h=hashlib.sha256(raw).hexdigest()
    if a.published_pool_sha256 != PUBLISHED_POOL_SHA256 or h != PUBLISHED_POOL_SHA256:
        raise ValueError('pool differs from sole published pool digest')
    record_raw=a.verified_beacon_record.read_bytes()
    record=strict_json(record_raw)
    beacon,verification=bound_beacon(record,a.round,a.randomness,chain_path=a.chain_info,
        round_path=a.round_response,verifier_path=a.verifier,verifier_python=a.verifier_python)
    ids=[r['id'] for r in csv.DictReader(io.StringIO(raw.decode('utf-8')),delimiter='\t')]
    if any(not re.fullmatch('[a-z][a-z0-9_]*', k) for k in ids):
        raise ValueError('noncanonical ASCII ID')
    result=choose(ids,a.randomness,h)
    result.update(round=a.round,pool_sha256=h,chain_hash=CHAIN['hash'],
        beacon_record_sha256=hashlib.sha256(record_raw).hexdigest(),
        signature_verification='pinned offline drand verifier executed successfully',
        raw_chain_info_sha256=verification['result']['chain_info_sha256'],
        raw_round_response_sha256=verification['result']['round_response_sha256'],
        verification=verification,beacon=beacon)
    with a.out.open('x',encoding='utf-8') as f:
        json.dump(result,f,indent=2);f.write('\n')


if __name__=='__main__': main()
