# Operator 2 draw report: round 6732926

Independent verification and permutation reproduction: PASS. The unchanged registered runbook command completed once, with exit code 0. Both archived endpoints authenticated round 6732926 and independently produced the same seed and complete 26-ID permutation.

- Operator: `census-operator-2-openai-codex`.
- Actual session model/version: **OpenAI Codex, GPT-6**, identified by the current session developer context. An exact serving/backend build identifier is not exposed; it cannot be independently established from these local inputs. No model-family/version change from the runbook identity is reported. No claim about the current CLI version is made.
- Session identity attestation: `census-001/draw/op2/DRAW-EXECUTION.json`. The unmodified runbook record retains its original backend-build placeholder; this attestation supplies the current-session disclosure.
- Registered round UTC: `2026-12-16T11:00:00Z`.
- Execution start UTC: `2026-12-16T11:02:10.426618+00:00`; execution end UTC: `2026-12-16T11:02:11.797812+00:00`.
- Independent operator record UTC: `2026-12-16T11:02:11.756407+00:00`.
- Report UTC: `2026-12-16T11:04:44.583060+00:00`.
- Working directory: `census-001/draw/op2`.
- Governing preamble read: `$OPERATOR_INSTRUCTIONS`.

## Frozen revision and evidence identity

All 300 entries of the sealed manifest passed the runbook check and a subsequent integrity audit. No qualified source, dependency, runbook, qualification output or staged input was changed.

| Artifact | SHA-256 |
| --- | --- |
| Frozen ROOT/SHA256SUMS | `3beb810cfe9e8936f0c0d48f4d359d5f1e23e6d4a425437cf1388864561084da` |
| RUNBOOK-DRAW.md | `ad0a5c588ac8f64df42d8e3b8bd660f254effb66951dc0ce52578c9b733afb7f` |
| Exact extracted runbook command | `479e249107398c3bcc5ee1896d9ba2163778e367133d9778f752e365aea8ed02` |
| Independent OPERATOR-2.json | `9eb5bc6126ead3d1e1356ca3d0e84cdddde7d69615a328db8a5328741adbea55` |
| Raw archive SHA256SUMS | `09f27d983bb22f046de3948d5d82841efcc08da3ad5649512d73a35b97f6cf93` |
| archive/FETCH-METADATA.json | `9b0503fddb9b31c3de1facca30948df514a56d6e10c0fb87756b416b56c2a9a5` |
| LIBRARY-LOCK.json | `ce755fb86bfb075e938c043fc6f0425e812a97b68988b8f82b0289a2b3e83a82` |
| qualify.py | `d99a1a5d3e8d78887524cfa1b225efbddc52b6254dbef699dac1425a6325927c` |
| shuffle.py | `e4acd600563a53d760b12e625e28582be5906ee2c4b659899c42e0d0b82dab39` |
| verify_round.mjs | `b39dc891fb571c461902c13c23db7f5869f304e9584cf263f9fdb96ee275f6e6` |

An exact content revision is identified by the frozen manifest digest above; no git mutation or new commit was performed. The operator output manifest contains 22 files and also passed verification.

## Commands and observed exits

The exact bash command was extracted byte-for-byte from the fenced block in RUNBOOK-DRAW.md, retained in `census-001/draw/op2/DRAW-RUN-COMMAND.sh`, and supplied on stdin to `/bin/bash`. This ran its embedded `python3 -B -` command without modifying any line. The wrapper recorded exit 0 and 1.371288 seconds. Its stdout and stderr were retained using exclusive creation. Every runbook child ran in the recorded working directory with an empty environment and a 30-second timeout.

| Command/check performed | Observed exit |
| --- | --- |
| `cat $OPERATOR_INSTRUCTIONS` | 0 |
| `pwd` | 0 |
| `sha256sum ROOT/SHA256SUMS` (initial literal-path mistake) | 1 |
| `cat RUNBOOK-DRAW.md` | 0 |
| `sha256sum SHA256SUMS` (correct assigned root) | 0 |
| `cat SHA256SUMS` | 0 |
| `date -u '+%Y-%m-%dT%H:%M:%SZ'` | 0; `2026-12-16T11:01:43Z` |
| `python3 --version` | 0; `Python 3.8.10` |
| `python3 -B -` extraction/exclusive-log wrapper invoking `/bin/bash` with the exact runbook command | 0 |
| `cat draw-6732926-op2/OPERATOR-2.json` (after it was written) | 0 |
| `cat archive/FETCH-METADATA.json` | 0 |
| `cat census-001/receipt/OPERATOR-2.json` (after the independent draw record was written) | 0 |
| `cat census-001/draw/raw/SHA256SUMS` | 0 |
| `python3 -B -` local record/command summary and endpoint JSON-value comparison | 0 |
| `python3 -B -` post-run integrity, four-input staging, fetch-metadata and output-manifest audit | 0 |
| `python3 -B -` exclusive report creation with record consistency assertions | 0 on successful completion |

The initial failed command produced exactly:

```text
sha256sum: ROOT/SHA256SUMS: No such file or directory
```

`ROOT` in the assignment denotes the assigned directory. The corrected digest matched the required value before any draw execution. There were no failed verifier or shuffle attempts and no draw rerun.

The following are the exact child commands from their command JSON records. Each exited 0; their separate started/command JSON, stdout and stderr files are retained.

verify-api_drand_sh: exit `0`, start UTC `2026-12-16T11:02:10.869921+00:00`, elapsed `0.366884` seconds.

```bash
$NODE census-001/draw/op2/verify_round.mjs --chain-info census-001/draw/op2/inputs/CHAIN-api_drand_sh.json --round-response census-001/draw/op2/inputs/ROUND-6732926-api_drand_sh.json --registered-chain-hash 8990e7a9aaed2ffed73dbd7092123d6f289930540d7651336225dc172e51b2ce --registered-public-key 868f005eb8e6e4ca0a47c8a77ceaa5309a47978a7c71bc5cce96366b5d7a569937c529eeda66c7293784a9402801af31 --registered-scheme pedersen-bls-chained --expected-round 6732926
```

shuffle-api_drand_sh: exit `0`, start UTC `2026-12-16T11:02:11.237332+00:00`, elapsed `0.034609` seconds.

```bash
/usr/bin/python3 -B census-001/draw/op2/shuffle.py --randomness c73e87f42787f2c9f21a273f838b8ed8284e1f426afee5f76be53263dc853095 --pool census-001/POOL-FINAL.tsv --registered-pool-digest 0c97429c0bfc8a37ef47e5d6f13a12b3c95b97a273ee7cd487f4e7a5d746d038
```

verify-drand_cloudflare_com: exit `0`, start UTC `2026-12-16T11:02:11.272791+00:00`, elapsed `0.416711` seconds.

```bash
$NODE census-001/draw/op2/verify_round.mjs --chain-info census-001/draw/op2/inputs/CHAIN-drand_cloudflare_com.json --round-response census-001/draw/op2/inputs/ROUND-6732926-drand_cloudflare_com.json --registered-chain-hash 8990e7a9aaed2ffed73dbd7092123d6f289930540d7651336225dc172e51b2ce --registered-public-key 868f005eb8e6e4ca0a47c8a77ceaa5309a47978a7c71bc5cce96366b5d7a569937c529eeda66c7293784a9402801af31 --registered-scheme pedersen-bls-chained --expected-round 6732926
```

shuffle-drand_cloudflare_com: exit `0`, start UTC `2026-12-16T11:02:11.690014+00:00`, elapsed `0.065568` seconds.

```bash
/usr/bin/python3 -B census-001/draw/op2/shuffle.py --randomness c73e87f42787f2c9f21a273f838b8ed8284e1f426afee5f76be53263dc853095 --pool census-001/POOL-FINAL.tsv --registered-pool-digest 0c97429c0bfc8a37ef47e5d6f13a12b3c95b97a273ee7cd487f4e7a5d746d038
```

Tool versions observed in the retained execution records: verifier `census-op2-noble-1.0.0`; shuffle `census-op2-shuffle-1.0.0`; Node `v22.23.2` at `$NODE` (SHA-256 `3517c2df0b2f8cd7f422b4b8450ef81c6889f08eb03e281d6de9079b15e6a327`); Python `3.8.10` at `/usr/bin/python3`. Both `@noble/curves` and `@noble/hashes` report `2.5.0`; their complete file maps and package lock digest are in OPERATOR-2.json. No package installation or network call was made.

## Raw inputs and fetch evidence

Each staged file and retained operator copy is byte-identical to its corresponding raw archive file. Each SHA-256 matches both the orchestrator raw SHA256SUMS and the supplied fetch metadata. These are four distinct endpoint responses; byte equality across endpoints is not asserted.

| Staged file under census-001/draw/op2/inputs | Bytes | SHA-256 |
| --- | --- | --- |
| CHAIN-api_drand_sh.json | 372 | `fcf35be5d74f73c785df566af0914881d18a5c5c9c875d530407295620cbd927` |
| ROUND-6732926-api_drand_sh.json | 520 | `210ddc5d78f159292b40cfe55652e10b282fe9773822d250b5656aa3fef43b1a` |
| CHAIN-drand_cloudflare_com.json | 373 | `e82b548c8ccfe4173cbb82c5241734348fee2b8d9b2f7e5190aa40a984be5ff1` |
| ROUND-6732926-drand_cloudflare_com.json | 520 | `57f3d4d1dc9ba26ad8783743a2631ca25c1675fce9105274892a93ece8aa8180` |

Supplied fetch times and URLs (read locally; no refetch):

| URL | Fetch start UTC | Fetch end UTC |
| --- | --- | --- |
| `https://api.drand.sh/info` | 2026-12-16T11:01:01.892Z | 2026-12-16T11:01:02.434Z |
| `https://api.drand.sh/public/6732926` | 2026-12-16T11:01:02.447Z | 2026-12-16T11:01:02.886Z |
| `https://drand.cloudflare.com/info` | 2026-12-16T11:01:02.891Z | 2026-12-16T11:01:02.985Z |
| `https://drand.cloudflare.com/public/6732926` | 2026-12-16T11:01:02.991Z | 2026-12-16T11:01:03.179Z |

Pool: `census-001/POOL-FINAL.tsv`, SHA-256 `0c97429c0bfc8a37ef47e5d6f13a12b3c95b97a273ee7cd487f4e7a5d746d038`, 26 distinct IDs. This is the sealed historical qualification snapshot of the registered pool. No historical-round randomness was used.

## Per-endpoint results

| Endpoint | Verification | Verify exit | Shuffle | Shuffle exit | Verifier UTC |
| --- | --- | --- | --- | --- | --- |
| api_drand_sh | PASS | 0 | PASS | 0 | 2026-12-16T11:02:11.220Z |
| drand_cloudflare_com | PASS | 0 | PASS | 0 | 2026-12-16T11:02:11.655Z |

- Registered and independently recomputed chain hash: `8990e7a9aaed2ffed73dbd7092123d6f289930540d7651336225dc172e51b2ce`.
- Registered public key: `868f005eb8e6e4ca0a47c8a77ceaa5309a47978a7c71bc5cce96366b5d7a569937c529eeda66c7293784a9402801af31`.
- Scheme: `pedersen-bls-chained`; authenticated round: `6732926`.
- Both endpoints agree exactly on signature, previous signature, randomness and recomputed chain hash. Their two shuffles agree exactly on randomness, pool digest, seed, all 26 IDs and first eight.
- Both raw cross-endpoint byte-comparison flags are false. The parsed chain-info JSON values agree, and the parsed round JSON values agree. No raw response was normalized or reconstructed.

Authenticated randomness:

```text
c73e87f42787f2c9f21a273f838b8ed8284e1f426afee5f76be53263dc853095
```

Seed:

```text
4e00c8e9e612e3c6873a7a192c64bd04c8bccbda121c5e21571eb4ffe12cd28d
```

Full 26-ID permutation, in order:

1. `graycode`
2. `ir_rc5`
3. `lpc`
4. `iec`
5. `st7735`
6. `dmx512`
7. `spdif`
8. `parallel`
9. `stepper_motor`
10. `morse`
11. `microwire`
12. `dsi`
13. `sdcard_sd`
14. `qi`
15. `em4305`
16. `mdio`
17. `sda2506`
18. `ook`
19. `dali`
20. `miller`
21. `tlc5620`
22. `ir_rc6`
23. `seven_segment`
24. `wiegand`
25. `tdm_audio`
26. `z80`

First eight IDs, in order: **graycode, ir_rc5, lpc, iec, st7735, dmx512, spdif, parallel**.

## Previously completed receipt gates

Per the assignment, push time, timestamp tokens, the four-hour lead and both operator confirmations were completed and published before the registered round. They were cited here without rerunning the receipt procedure. Public location supplied by the assignment: [census-001/receipt](https://github.com/joshvern/lyrebird-trial/tree/master/census-001/receipt). This link was not fetched in this session.

Prior operator-2 confirmation: `census-001/receipt/OPERATOR-2.json`, SHA-256 `fc035fc32df08a91025cbe5ab98b5b760caff44f3f69817ee1c3fc13caf9bddb`, result `CONFIRMED`, confirmation UTC `2026-12-16T02:33:06Z`. Its registered repository is `https://github.com/joshvern/lyrebird-trial`, registration commit `9110780c45b210ce7b6c5216d1aa607494d94d38`, registered SHA256SUMS digest `9324e5c4ec5f04b3e2cd482d01fc28ca8915e8de7b5d7af4fb8c470a762a1211`.

That prior record cites push UTC `2026-12-16T02:27:19Z`, valid timestamp-token genTime `2026-12-16T02:27:27.171000Z` with verification exit 0, receipt UTC `2026-12-16T02:27:27.171000Z`, and lead `30752.829` seconds against the required 14400 seconds. These are references to completed pre-round checks, not newly performed gate verification. The two-confirmation publication gate is carried forward from the explicit assignment; operator 1 outputs were not consulted.

## Checks and limits

| Check | Status | Evidence/limit |
| --- | --- | --- |
| Required frozen manifest digest | PASS | Exact registered SHA-256 match before execution |
| Sealed source/dependency/qualification manifest | PASS | 300 entries checked; DRAW-AUDIT.json |
| Exact runbook execution | PASS | Extracted command equality; wrapper and all four child exits 0 |
| api.drand.sh round authentication | PASS | verify-api_drand_sh.stdout and .command.json |
| drand.cloudflare.com round authentication | PASS | verify-drand_cloudflare_com.stdout and .command.json |
| api.drand.sh permutation | PASS | shuffle-api_drand_sh.stdout and .command.json |
| drand.cloudflare.com permutation | PASS | shuffle-drand_cloudflare_com.stdout and .command.json |
| Endpoint authenticated-field and permutation agreement | PASS | OPERATOR-2.json; 26 distinct IDs; ordered prefix matches |
| Four raw input copies and metadata hashes | PASS | Four comparisons to raw originals, manifest and fetch metadata |
| Retained operator evidence integrity | PASS | All 22 operator-output manifest entries verified |
| Literal ROOT/SHA256SUMS diagnostic | FAIL | Initial path error, exit 1, retained above; corrected before draw |
| Receipt-gate revalidation | NOT RUN | Completed earlier; cited as instructed |
| Network/refetch, publication, git mutation | NOT RUN | Outside authorized task; no such commands executed |
| Exact backend model/build identification | NOT RUN | Not exposed by this session; reported identity is GPT-6 from developer context |

No cryptographic or permutation issue remains open under the stated archived-input and precompleted-receipt conditions. Independent comparison to operator 1 is left to the orchestrator; this operator has not read any operator-1 verification output or other draw record. No organizer verifier/draw source was read, imported or run. No path with a forbidden component was opened, listed or searched. All created files used exclusive creation under the assigned root.

## Files created

Existing files changed: none. Files created in this session (absolute paths):

- `census-001/draw/op2/DRAW-RUN-COMMAND.sh`
- `census-001/draw/op2/DRAW-RUN.stdout`
- `census-001/draw/op2/DRAW-RUN.stderr`
- `census-001/draw/op2/DRAW-EXECUTION.json`
- `census-001/draw/op2/DRAW-AUDIT.json`
- `census-001/draw/op2/DRAW-REPORT.md`
- `census-001/draw/op2/record/START.json`
- `census-001/draw/op2/record/OPERATOR-2.json`
- `census-001/draw/op2/record/SHA256SUMS`
- `census-001/draw/op2/record/CHAIN-api_drand_sh.json`
- `census-001/draw/op2/record/ROUND-6732926-api_drand_sh.json`
- `census-001/draw/op2/record/CHAIN-drand_cloudflare_com.json`
- `census-001/draw/op2/record/ROUND-6732926-drand_cloudflare_com.json`
- `census-001/draw/op2/record/verify-api_drand_sh.started.json`
- `census-001/draw/op2/record/verify-api_drand_sh.stdout`
- `census-001/draw/op2/record/verify-api_drand_sh.stderr`
- `census-001/draw/op2/record/verify-api_drand_sh.command.json`
- `census-001/draw/op2/record/shuffle-api_drand_sh.started.json`
- `census-001/draw/op2/record/shuffle-api_drand_sh.stdout`
- `census-001/draw/op2/record/shuffle-api_drand_sh.stderr`
- `census-001/draw/op2/record/shuffle-api_drand_sh.command.json`
- `census-001/draw/op2/record/verify-drand_cloudflare_com.started.json`
- `census-001/draw/op2/record/verify-drand_cloudflare_com.stdout`
- `census-001/draw/op2/record/verify-drand_cloudflare_com.stderr`
- `census-001/draw/op2/record/verify-drand_cloudflare_com.command.json`
- `census-001/draw/op2/record/shuffle-drand_cloudflare_com.started.json`
- `census-001/draw/op2/record/shuffle-drand_cloudflare_com.stdout`
- `census-001/draw/op2/record/shuffle-drand_cloudflare_com.stderr`
- `census-001/draw/op2/record/shuffle-drand_cloudflare_com.command.json`

OUTCOME: ACCEPT
