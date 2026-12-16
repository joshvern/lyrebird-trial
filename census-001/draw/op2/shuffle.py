"""Independent implementation of the PREREG SHA-256 stream shuffle (stdlib only)."""
import argparse
import csv
import hashlib
import io
import json
from pathlib import Path
import re
import sys

VERSION = "census-op2-shuffle-1.0.0"
FORBIDDEN = {"custody", "grades", "nonces", "stage", "peer"}


def permitted(path):
    path = Path(path).absolute()
    if FORBIDDEN.intersection(path.parts):
        raise ValueError("forbidden path component")
    resolved = path.resolve()
    if FORBIDDEN.intersection(resolved.parts):
        raise ValueError("forbidden resolved path component")
    return resolved


def hex32(text, name):
    if not isinstance(text, str) or not re.fullmatch(r"[0-9a-f]{64}", text):
        raise ValueError(f"{name} must be 32 bytes of lowercase hex")
    return bytes.fromhex(text)


def word_stream(seed):
    for counter in range(1 << 64):
        block = hashlib.sha256(seed + counter.to_bytes(8, "big")).digest()
        for offset in range(0, 32, 8):
            yield int.from_bytes(block[offset:offset + 8], "big")
    raise ValueError("counter exhausted")


def fisher_yates(ids, words):
    """Consume one continuous stream, including words rejected at each modulus."""
    result = sorted(ids, key=lambda x: x.encode("ascii"))
    consumed = rejected = 0
    words = iter(words)
    for i in range(len(result) - 1, 0, -1):
        modulus = i + 1
        limit = (1 << 64) - ((1 << 64) % modulus)
        while True:
            value = next(words)
            if type(value) is not int or not 0 <= value < (1 << 64):
                raise ValueError("word outside unsigned 64-bit range")
            consumed += 1
            if value < limit:
                j = value % modulus
                result[i], result[j] = result[j], result[i]
                break
            rejected += 1
    return result, consumed, rejected


def compute(randomness, pool_path, registered_pool_digest):
    random_bytes = hex32(randomness, "randomness")
    pool_digest = hex32(registered_pool_digest, "registered pool digest")
    raw = permitted(pool_path).read_bytes()
    if hashlib.sha256(raw).digest() != pool_digest:
        raise ValueError("pool raw-byte digest differs from registration")
    reader = csv.DictReader(io.StringIO(raw.decode("utf-8"), newline=""), delimiter="\t", strict=True)
    if reader.fieldnames is None or reader.fieldnames.count("id") != 1:
        raise ValueError("pool requires exactly one id column")
    ids = []
    for row in reader:
        identifier = row.get("id")
        if None in row or any(value is None for value in row.values()):
            raise ValueError("malformed pool row")
        if not isinstance(identifier, str) or not re.fullmatch(r"[a-z0-9_]+", identifier):
            raise ValueError("pool ID must be nonempty ASCII lowercase, digit or underscore")
        ids.append(identifier)
    if not ids or len(ids) != len(set(ids)):
        raise ValueError("pool must be nonempty with unique IDs")
    seed = hashlib.sha256(random_bytes + pool_digest).digest()
    permutation, consumed, rejected = fisher_yates(ids, word_stream(seed))
    return {"verdict": "PASS", "shuffle": VERSION, "randomness": randomness,
            "pool_sha256": pool_digest.hex(), "pool_count": len(ids), "seed": seed.hex(),
            "permutation": permutation, "first_eight": permutation[:8],
            "words_consumed": consumed, "words_rejected": rejected}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--randomness", required=True)
    parser.add_argument("--pool", required=True)
    parser.add_argument("--registered-pool-digest", required=True)
    args = parser.parse_args()
    try:
        result = compute(args.randomness, args.pool, args.registered_pool_digest)
        print(json.dumps(result, sort_keys=True))
        return 0
    except (ValueError, OSError, UnicodeError, csv.Error, StopIteration) as exc:
        print(json.dumps({"verdict": "FAIL", "error": str(exc)}, sort_keys=True))
        return 1


if __name__ == "__main__":
    sys.exit(main())
