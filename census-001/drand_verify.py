#!/usr/bin/env python3
"""Offline verifier for the registered default pedersen-bls-chained network.

Protocol references: drand v1.5.11 crypto/schemes.go (NewPedersenBLSChained,
RandomnessFromSignature), chain/info.go (Info.Hash), and the BLS draft's basic
minimal-public-key ciphersuite. Source URLs and locations are in the preregistration.
No network, clock, endpoint fetch, random draw, or firmware execution is used.
"""
import argparse
import hashlib
import importlib.metadata
import json
from pathlib import Path
import re
import struct
import sys

VERSION = "census-drand-verify-1.0.0"
SCHEME = "pedersen-bls-chained"
DST = b"BLS_SIG_BLS12381G2_XMD:SHA-256_SSWU_RO_NUL_"
PY_ECC_VERSION = "8.0.0"
PY_ECC_TREE_SHA256 = "6b8a4002c04b5a897841f3ba4b8e6d8ea0148d48e8150fc0d78945d8c9e787d0"


class FailedCheck(Exception):
    def __init__(self, check, detail):
        super().__init__(detail)
        self.check = check


def require(ok, check, detail):
    if not ok:
        raise FailedCheck(check, detail)


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def canonical_hex(value, length, check):
    require(isinstance(value, str) and re.fullmatch('[0-9a-f]{%d}' % (2 * length), value) is not None,
            check, 'expected canonical lowercase %d-byte hex' % length)
    return bytes.fromhex(value)


def strict_json(raw):
    def pairs(items):
        result = {}
        for key, value in items:
            require(key not in result, 'json', 'duplicate JSON key')
            result[key] = value
        return result
    def nonfinite(value):
        raise FailedCheck('json', 'nonfinite JSON number')
    value = json.loads(raw.decode('utf-8'), object_pairs_hook=pairs, parse_constant=nonfinite)
    require(isinstance(value, dict), 'json', 'top-level JSON must be an object')
    return value


def environment():
    require(sys.version_info[:3] == (3, 12, 13), 'python_version', 'requires Python 3.12.13')
    require(importlib.metadata.version('py-ecc') == PY_ECC_VERSION, 'py_ecc_version', 'requires py-ecc 8.0.0')
    import py_ecc
    package = Path(py_ecc.__file__).resolve().parent
    files = {}
    for path in sorted(package.rglob('*')):
        if path.is_file():
            require(not path.is_symlink(), 'py_ecc_tree', 'package file is a symlink')
            files[path.relative_to(package).as_posix()] = digest(path.read_bytes())
    tree = digest(json.dumps(files, sort_keys=True, separators=(',', ':')).encode('utf-8'))
    require(len(files) == 33 and tree == PY_ECC_TREE_SHA256, 'py_ecc_tree', 'installed py_ecc tree differs from qualified 33-file tree')
    from py_ecc.bls import G2Basic
    require(G2Basic.DST == DST, 'ciphersuite', 'G2Basic domain separation tag mismatch')
    return G2Basic, tree


def verify(chain_raw, round_raw, registered_chain_hash, registered_public_key, expected_round=None):
    reg_hash = canonical_hex(registered_chain_hash, 32, 'registration_chain_hash')
    reg_key = canonical_hex(registered_public_key, 48, 'registration_public_key')
    chain, beacon = strict_json(chain_raw), strict_json(round_raw)
    require(chain.get('schemeID') == SCHEME, 'scheme', 'scheme does not equal registered pedersen-bls-chained')
    public_key = canonical_hex(chain.get('public_key'), 48, 'public_key_encoding')
    require(public_key == reg_key, 'public_key', 'chain public key differs from registration')
    claimed_hash = canonical_hex(chain.get('hash'), 32, 'chain_hash_encoding')
    require(claimed_hash == reg_hash, 'chain_hash_binding', 'chain-info hash differs from registration')
    # This verifier is deliberately scoped to the default beacon registered by
    # census-001. Info.Hash omits the default ID and does not include the scheme.
    metadata = chain.get('metadata')
    require(isinstance(metadata, dict) and metadata.get('beaconID') == 'default',
            'beacon_id', 'only explicit metadata.beaconID=default is supported')
    period, genesis = chain.get('period'), chain.get('genesis_time')
    require(type(period) is int and 0 < period < 2**32, 'chain_period', 'period must be a positive uint32 in seconds')
    require(type(genesis) is int and -(2**63) <= genesis < 2**63, 'chain_genesis', 'genesis_time must be int64 seconds')
    genesis_seed = canonical_hex(chain.get('groupHash'), 32, 'genesis_seed')
    computed_hash = hashlib.sha256(struct.pack('>Iq', period, genesis) + public_key + genesis_seed).digest()
    require(computed_hash == reg_hash, 'chain_hash_recomputed', 'recomputed chain-info hash differs from registration')
    number = beacon.get('round')
    require(type(number) is int and 1 <= number < 2**64, 'round', 'round must be a positive uint64')
    if expected_round is not None:
        require(type(expected_round) is int and number == expected_round, 'expected_round', 'response round differs from the requested registered round')
    signature = canonical_hex(beacon.get('signature'), 96, 'signature_encoding')
    previous = canonical_hex(beacon.get('previous_signature'), 32 if number == 1 else 96, 'previous_signature_encoding')
    if number == 1:
        require(previous == genesis_seed, 'genesis_link', 'round 1 must use the bound genesis seed')
    message = hashlib.sha256(previous + struct.pack('>Q', number)).digest()
    G2Basic, tree = environment()
    require(G2Basic.Verify(public_key, message, signature), 'bls_signature', 'signature does not authenticate previous_signature and round')
    randomness = hashlib.sha256(signature).digest()
    supplied = 'randomness' in beacon
    if supplied:
        value = canonical_hex(beacon['randomness'], 32, 'randomness_encoding')
        require(value == randomness, 'randomness', 'randomness differs from SHA256(signature)')
    return dict(status='PASS', verifier=VERSION, scheme=SCHEME,
        registered_chain_hash=registered_chain_hash, recomputed_chain_hash=computed_hash.hex(),
        registered_public_key=registered_public_key, round=number, message_sha256=message.hex(),
        randomness=randomness.hex(), randomness_field_present=supplied,
        chain_info_sha256=digest(chain_raw), round_response_sha256=digest(round_raw),
        py_ecc_version=PY_ECC_VERSION, py_ecc_tree_sha256=tree,
        verifier_sha256=digest(Path(__file__).read_bytes()))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--version', action='version', version=VERSION)
    parser.add_argument('--chain-info', type=Path, required=True)
    parser.add_argument('--round-response', type=Path, required=True)
    parser.add_argument('--registered-chain-hash', required=True)
    parser.add_argument('--registered-public-key', required=True)
    parser.add_argument('--expected-round', type=int)
    args = parser.parse_args()
    try:
        result = verify(args.chain_info.read_bytes(), args.round_response.read_bytes(),
                        args.registered_chain_hash, args.registered_public_key, args.expected_round)
    except FailedCheck as exc:
        print(json.dumps(dict(status='FAIL', check=exc.check, detail=str(exc)), sort_keys=True), file=sys.stderr)
        return 1
    except (OSError, ValueError, KeyError, TypeError, ImportError, importlib.metadata.PackageNotFoundError) as exc:
        print(json.dumps(dict(status='FAIL', check='input_or_runtime', detail=type(exc).__name__ + ': ' + str(exc)), sort_keys=True), file=sys.stderr)
        return 2
    print(json.dumps(result, sort_keys=True, separators=(',', ':')))
    return 0


if __name__ == '__main__':
    sys.exit(main())
