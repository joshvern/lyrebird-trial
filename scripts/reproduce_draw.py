#!/usr/bin/env python3
"""Reproduce and check the sealed 21-ticket draw, entirely offline."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys


TABLE_SHA256 = "7050df7f5b366541d81a15708d8eefd1ac88ed4c576eed934949ade016923eff"
TABLE_BYTES = 134700
DOMAIN = b"PinScript-outside-002\0"
PULSE_TIME = "2026-12-14T00:00:00Z"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def reproduce(table_bytes, beacon_record, recorded):
    require(len(table_bytes) == TABLE_BYTES, "table byte length differs")
    require(hashlib.sha256(table_bytes).hexdigest() == TABLE_SHA256,
            "table SHA-256 differs")
    table = json.loads(table_bytes)
    ids = sorted((row["id"] for row in table["decoders"]
                  if row["classification"] == "ELIGIBLE"),
                 key=lambda value: value.encode("utf-8"))
    require(len(ids) == len(set(ids)) == 21, "eligible inventory differs")
    pulse = beacon_record["pulse"]
    require(pulse["timeStamp"] in (PULSE_TIME, "2026-12-14T00:00:00.000Z"),
            "wrong beacon timestamp")
    output = pulse["outputValue"]
    require(isinstance(output, str) and re.fullmatch(r"[0-9a-fA-F]{128}", output),
            "outputValue must encode exactly 64 bytes")
    receipt = recorded["receipt"]
    require(receipt["table_sha256"] == TABLE_SHA256
            and receipt["table_bytes"] == TABLE_BYTES
            and receipt["eligible_ids"] == ids
            and receipt["round_sizes"] == [20, 1]
            and receipt["pulse"] == PULSE_TIME
            and receipt["domain"] == DOMAIN[:-1].decode("ascii"),
            "draw receipt fields differ")
    require(recorded["pulse"] == pulse, "saved pulse differs from DRAW.json")
    base = DOMAIN + len(table_bytes).to_bytes(8, "big") + table_bytes + bytes.fromhex(output)
    rows = [{"id": ticket, "i": i,
             "key": hashlib.sha256(base + i.to_bytes(8, "big")).hexdigest()}
            for i, ticket in enumerate(ids)]
    rows.sort(key=lambda row: (bytes.fromhex(row["key"]), row["id"].encode("utf-8")))
    result = {"round1": rows[:20], "round2": rows[20:]}
    require(recorded["round1"] == result["round1"]
            and recorded["round2"] == result["round2"],
            "computed ranking differs from DRAW.json")
    return result


def main():
    root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--table", type=Path, default=root / "draw/ELIGIBILITY.json")
    parser.add_argument("--beacon", type=Path, default=root / "draw/beacon.json")
    parser.add_argument("--draw", type=Path, default=root / "draw/DRAW.json")
    parser.add_argument("--json", action="store_true", help="print both computed rounds as JSON")
    args = parser.parse_args()
    try:
        result = reproduce(args.table.read_bytes(), json.loads(args.beacon.read_bytes()),
                           json.loads(args.draw.read_bytes()))
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as error:
        print("FAIL: {}".format(error), file=sys.stderr)
        return 1
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print("PASS: all 21 tickets and ranking keys match DRAW.json (20 + 1).")
        for position, row in enumerate(result["round1"] + result["round2"], 1):
            print("{:02d} {}".format(position, row["id"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
