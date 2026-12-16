# Census-001 draw: drand round 6732926

The census drew its eight sigrok decoder IDs from the registered pool of 26 with
drand round 6732926, as [PREREG.md](../PREREG.md) requires. Two operators verified
the round independently and produced the same complete permutation. The ten
registered files in `census-001/` are unchanged.

| Item | Value |
|---|---|
| Registered round | 6732926, `T_round` 2026-12-16T11:00:00Z |
| Responses fetched | 2026-12-16T11:01:01.892Z to 11:01:03.179Z (`raw/*.fetch.json`) |
| Endpoints | `https://api.drand.sh` and `https://drand.cloudflare.com`, chain and round each |
| Chain hash | `8990e7a9aaed2ffed73dbd7092123d6f289930540d7651336225dc172e51b2ce` (the registered value) |
| Verified randomness | `c73e87f42787f2c9f21a273f838b8ed8284e1f426afee5f76be53263dc853095` (both endpoints) |
| Pool SHA-256 (`POOL-FINAL.tsv`) | `0c97429c0bfc8a37ef47e5d6f13a12b3c95b97a273ee7cd487f4e7a5d746d038` |
| Seed | `4e00c8e9e612e3c6873a7a192c64bd04c8bccbda121c5e21571eb4ffe12cd28d` |
| Official draw input | the `api.drand.sh` chain and round responses |

## Result

The first eight IDs are the draw and the fixed report order:

1. graycode
2. ir_rc5
3. lpc
4. iec
5. st7735
6. dmx512
7. spdif
8. parallel

The other 18, in order: stepper_motor, morse, microwire, dsi, sdcard_sd, qi,
em4305, mdio, sda2506, ook, dali, miller, tlc5620, ir_rc6, seven_segment, wiegand,
tdm_audio, z80.

## Operators

Neither operator is a person. They are the same two as in the
[receipts](../receipt/README.md).

**Operator 1** is the organizer's agent (Anthropic Claude Opus 5.5). It fetched
both endpoints after `T_round` and ran the registered verifier on each
(`op1/`): CPython 3.12.13, `py_ecc` 8.0.0, verifier `census-drand-verify-1.0.0`.
Both exited 0 with status PASS and the same randomness. It wrote
`verified-beacon-record.json` only after operator 2's report ended in
`OUTCOME: ACCEPT`. It then ran the registered `draw.py` to produce `DRAW-001.json`.

**Operator 2** is an independent verifier agent from a different model family
(Codex, GPT-6-based). It ran in a separate sandbox with no network. It worked
only from byte copies of the four responses (`op2/inputs/`) and its own tools,
which it qualified before the round: `op2/verify_round.mjs` (Node 22.23.2 with
`@noble/curves` and `@noble/hashes` 2.5.0, file map in `op2/LIBRARY-LOCK.json`) and
`op2/shuffle.py` (Python 3.8.10). Neither tool shares code with the registered
verifier or `draw.py`. Operator 2 ran its pre-written runbook command unchanged
(`op2/RUNBOOK-DRAW.md`, `op2/DRAW-RUN-COMMAND.sh`). Each command, its start
record, stdout, stderr and exit code are kept in `op2/record/`. Its report is
`op2/DRAW-REPORT.md`. It did not see operator 1's verification output or draw
record.

Operator 1 compared all 26 positions, the first eight and the seed in
`DRAW-001.json` with operator 2's `op2/record/OPERATOR-2.json`. They are
identical.

## What was changed for publication

The records were written on the operators' machine and contain local absolute
paths. In these copies, each local path is replaced by its repository-relative
equivalent; nothing else is changed. Where a program has no copy here, its path
is replaced by a name:

- `$QUALIFIED_PYTHON` is operator 1's CPython 3.12.13 environment with `py_ecc` 8.0.0.
  `op1/tool-hashes.txt` gives its SHA-256.
- `$NODE` is the Node 22.23.2 binary. `op2/DRAW-REPORT.md` gives its SHA-256.
- `$OPERATOR_INSTRUCTIONS` is the standing instruction file that operator 2 read.

`NORMALIZATION.tsv` lists every published file with the SHA-256 of the original
and of the copy, and how many paths each substitution rule replaced. 22 of the
60 files changed. The 38 unchanged files include all four raw responses. Each
rule is one fixed byte string mapped to another, applied in order:

| Rule | Local prefix | Published as |
|---|---|---|
| S1 | operator 1's copy of the registered `census-001/` folder | `census-001/` |
| S2 | operator 2's record folder | `census-001/draw/op2/record/` |
| S3, S5 | operator 2's input folder | `census-001/draw/op2/inputs/` |
| S4 | operator 2's copy of `POOL-FINAL.tsv` (same SHA-256) | `census-001/POOL-FINAL.tsv` |
| S6, S7 | operator 2's working folder | `census-001/draw/op2/` |
| S8 | operator 1's draw folder | `census-001/draw/` |
| S9 | operator 2's pre-round confirmation (same SHA-256) | `census-001/receipt/OPERATOR-2.json` |
| S10 | operator 1's Python | `$QUALIFIED_PYTHON` |
| S11 | operator 2's Node | `$NODE` |
| S12 | operator 2's instruction file | `$OPERATOR_INSTRUCTIONS` |

The records quote hashes of their originals. `DRAW-001.json` field
`beacon_record_sha256` is the original `verified-beacon-record.json`
(`f4c28291…`). `verified-beacon-record.json` field `record_sha256` is the original
`OPERATOR-2.json` (`9eb5bc61…`). `NORMALIZATION.tsv` maps each one to its
published copy.

`WITHHELD.tsv` lists five files that are not published, with their SHA-256 and
size. The four HTTP header files are not required by the registration, and
include a content-delivery edge location. The fifth is operator 2's internal file
audit, which contains 335 local paths; its result (300 of 300 sealed entries
verified) is stated in `op2/DRAW-REPORT.md`. Because of these files,
`raw/SHA256SUMS` lists four files that are not here.

## Timestamps

`DRAW-001.original.freetsa.tsr` is an RFC 3161 token from FreeTSA over the
SHA-256 of the original `DRAW-001.json`. That is
`49780d3d6268e129b07a38f62666c3ab0966d31b4018f93981bab28df65512b5`, the first
row of `NORMALIZATION.tsv`. `SHA256SUMS.freetsa.tsr` is a token over this folder's
`SHA256SUMS`. FreeTSA's certificates are in `../receipt/`.

## Verify

From this folder:

```sh
sha256sum -c SHA256SUMS
(cd raw && sha256sum -c --ignore-missing SHA256SUMS)
openssl ts -verify -in SHA256SUMS.freetsa.tsr -data SHA256SUMS -CAfile ../receipt/cacert.pem -untrusted ../receipt/tsa.crt
openssl ts -verify -in DRAW-001.original.freetsa.tsr -digest 49780d3d6268e129b07a38f62666c3ab0966d31b4018f93981bab28df65512b5 -CAfile ../receipt/cacert.pem -untrusted ../receipt/tsa.crt
```

To reproduce the draw from the repository root: `drand_verify.py` needs `py_ecc`
8.0.0, installed as the registered 33-file tree. `draw.py` also checks its
verifier interpreter's SHA-256, so it runs only with the qualified interpreter.
These two commands repeat its two steps: verification, then the registered
shuffle, using operator 2's independent implementation.

```sh
python3 -I -B census-001/drand_verify.py --chain-info census-001/draw/raw/api_drand_sh__info.json \
  --round-response census-001/draw/raw/api_drand_sh__public_6732926.json \
  --registered-chain-hash 8990e7a9aaed2ffed73dbd7092123d6f289930540d7651336225dc172e51b2ce \
  --registered-public-key 868f005eb8e6e4ca0a47c8a77ceaa5309a47978a7c71bc5cce96366b5d7a569937c529eeda66c7293784a9402801af31 \
  --expected-round 6732926
python3 -B census-001/draw/op2/shuffle.py --randomness c73e87f42787f2c9f21a273f838b8ed8284e1f426afee5f76be53263dc853095 \
  --pool census-001/POOL-FINAL.tsv --registered-pool-digest 0c97429c0bfc8a37ef47e5d6f13a12b3c95b97a273ee7cd487f4e7a5d746d038
```

Before publishing, operator 1 ran these from a fresh clone with the published
files added. The verifier's output was byte-identical to `op1/` for both
endpoints. `shuffle.py`'s output was byte-identical to operator 2's recorded
output. Running `draw.py` again on the published files gave the same seed and
permutation; only the command paths and `beacon_record_sha256` differ, as
described above.
