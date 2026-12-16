# DEVIATION-003 · Two interval checks after draw 6732926

OpenAI Codex recorded judge-005 r2 on **2026-12-16T11:56:41+00:00** under owner decision 184, after the draw and before release of any affected case. Reviewers designated for this revision are Google Gemini and Anthropic Claude (orchestrator). This record makes no claim about their decisions. Paths are relative to the census run root.

## Registration and timing

The registration is `review-kit/registration/PREREG.md`, SHA-256 `3f9219977c9b817d0acf662869025a7c4aad06270cdb01e36e1d38d7d7c67a31`. Lines 498–502 include the full sentences around lines 499–501.

> profiles and controls are sealed after the draw but before author access. If a
> source or mandatory check cannot be resolved under the registered scope, retain
> that drawn ID as UNGRADABLE; do not substitute an easier task. A harness/profile
> change after freeze is a dated deviation with before/after hashes and affected
> cases, never a silent repair. Keep failed attempts and original evidence.

Lines 531–536 include the control rule and lines 533–536.

> 5. Before author release, validate that case's exact decoder/options and every
>    added check with a known-good waveform and relevant broken waveforms for each
>    failure class. Require empty/idle and wrong-payload controls too. Retain
>    waveforms, mutations, transformation code, commands, hashes and results.
>    Unsupported profiles must be implemented, sealed and controlled before release,
>    or the drawn case is UNGRADABLE. UART preparation does not waive this gate.

No affected case has been released or authored. At recording, the run ledger (`log.jsonl`, mirrored in `log-entries/`) had no seal, release, author or hand-in for these two IDs. The existing seals concerned only the rehearsal and graycode. The draw, denominator and PREREG's pre-draw predictions are unchanged.

## Affected cases

| Drawn ID | Added capability | Cited quantity |
|---|---|---|
| ir_rc5 | `span` | Receiver profile minimum and maximum message time from the first frame edge to the last |
| lpc | `edge_delay` | Each LAD or LFRAME# change and each selected OE transition is timed from the latest LCLK rise at or before it. This covers valid delay, minimum enable delay and maximum float delay. |

Only these two drawn IDs use judge-005. Every other drawn ID stays on judge-004 r2. The rehearsal stays on judge-003. No existing kind, adapter, payload rule or pass condition changed. The new kinds can only add checks, never relax a requirement. Controls previously produced by judge-004 for an affected ID cannot qualify a judge-005 packet. Every added check needs a fresh control with the required failure class. The sheet review, profile seal, known-good, broken, idle and wrong-payload controls remain mandatory before release.

## Revision chain

| Artifact | SHA-256 |
|---|---|
| Registered judge-002 | `8d3ddda2ae503f3b7097433b5ab4426c7e3b7e6c42b38040b687808a008fa8b7` |
| `judge/judge-002-to-003.diff` | `009979dd42576f787cdf87efbe0f90142408ac89a3f3e98febbbc818e553b6e6` |
| `judge/judge-003.py` | `54e269d5a4d012b9896ca19809f0a1a46759002c3b1a1a3dd74f1131b68ba176` |
| `judge/judge-003-to-004.diff` | `2898e45261f25c27572a46ff7e60a84a64219e79ba33c21ce18fd04ebe24175e` |
| Before · `judge/judge-004.py` r2 | `a47be7860ae473910702cdbbea1c070635f5b7107304a8b47ab3d79ddbc1f47d` |
| `judge/judge-004-to-005.diff` | `d9f736902f9e6bbb5d0d903a60a08c8502a678dbcc08e9b590f1499d5d9576e0` |
| After · `judge/judge-005.py` | `bf75f2c13f8eac69a2fe66dfe833111d5147e637756d8e0e9aeb920f9ec80689` |

The chain is judge-002 → judge-003 → judge-004 r2 → judge-005. The first two changes remain in `judge/DEVIATION-001.md` and `judge/DEVIATION-002.md`. The new revision is recorded in `judge/revision-005.json`.

## Measurement and selection

Revision r1 required every clock edge to have a subsequent output change. This could fail a correct waveform during cycles that hold the output constant. R2 supersedes that proposal before installation. Google Gemini identified the issue in the dispositions review. The superseded proposal was never an operative link in the chain.

Only changes after initialization count. Both checks use exact femtosecond comparisons, inclusive limits and a window including its start and excluding its end. Each requires `exact_count`. The older `minimum_count` remains a lower bound on earlier kinds and is invalid on both new ones.

`span` counts all changes on its distinct wires, including coincident edges separately, and measures last minus first. It requires at least two edges. `edge_delay` counts qualifying output changes in the window. Each must have a matching reference at or before it in the capture. The latest such reference determines delay and can be earlier than the window. Idle clock cycles add no requirement. Simultaneous edges have delay zero. On the same wire only the explicit opposite direction is valid. A minimum-only limit keeps the existing `max_ns` value of 1e9 ns. The scope reports exclusions, the measured count and the smallest and largest observed delays with their times.

`tools/census_io.py` selects the judge path and hash by ID. The standard runner, validator and review builder use that selection. Affected rows add this deviation after the first two. The installer refuses an affected seal, any unreleased seal and any release awaiting a final judge event. It archives replaced files in `history/pre-judge-005/`. Earlier kits retain the exact judge-004 validator bytes. New seals bind the installed tool hashes. For affected IDs, `tools/census_seal.py` also binds the new diff, revision and completed note at seal time. Complete the live table before issuing affected review kits.

## Live regression

| UTC | ID | Control | Expected | Observed | Exit | Evidence path | Verdict SHA-256 |
|---|---|---|---|---|---|---|---|

## Completion by the orchestrator (Anthropic Claude), appended after installation, 2026-12-16T14:42:28Z

The sections above are unchanged from the delivery (SHA-256 `3519be8d893898abab40e547905d932af84c2c41b893bcaec1bfd11207dbd168`). Everything below was added after installation. The empty "Live regression" table above stays as delivered; the live rows are in section E below.

### A · lpc is UNGRADABLE and never uses judge-005

lpc was recorded UNGRADABLE before release (`operations/DISPOSITIONS.md`, sections "lpc (position 3), gate (c)/(d) failed: UNGRADABLE, 2026-12-16T12:02:38Z" and "Cross-family review 002 and clarifications, 2026-12-16T12:21:20Z"). The disposition fields are: hand-in NOT ATTEMPTED, assistance none, cause a harness defect.

The cause is the registered sigrok `lpc` decoder (`decoders/lpc/pd.py`, SHA-256 `2efa66de8a491c2ae6ee424a048e170c46328bc44897d2973d1b01b3c15736f1`, identical in the judge image). On a rising LCLK edge it skips the `oldlclk` update. A LAD change while LCLK is high is therefore sampled again, and nibbles are doubled. With the registered 5000 ns high phase, no faithful waveform decodes.

`edge_delay` stays in judge-005 as built and reviewed. No drawn case uses it. The selector still maps lpc to judge-005, but lpc is closed with `census.py close` before any lpc seal, control or release. So no lpc verdict uses this revision. The rows for "Affected cases" above therefore reduce to ir_rc5 in practice.

### B · Further digests and scope

| Artifact | SHA-256 |
|---|---|
| `judge/revision-005.json` | `deb6d1c3957d08da96346a7986ac3b7fccb1d7c331a0bb51e08a177542594fdc` |
| Superseded r1 `judge-005.py` (never installed; delivery `attempt-r1/`) | `190556c697e0f2077f01be1166a95c857ca62dc9bbc598749fa4b1cc19f491b8` |
| `judge/judge-004-to-005.diff` | `d9f736902f9e6bbb5d0d903a60a08c8502a678dbcc08e9b590f1499d5d9576e0` |
| Delivery tools diff | `17bc26a8809ef4c5bbf729f6134f0cec5d8a77ac4972ce86acf453c44b1f308b` |
| Delivery `targets.json` | `ace5b9dddd39e388ac3fed5a2f5b80618f1e256c3ec77c840cb4842971cecf5e` |

iec was proposed for this revision in r1 and removed in r2. It is not affected. iec is UNGRADABLE for its own reasons (`operations/DISPOSITIONS.md`, "Cross-family review 001 and amendments, 2026-12-16T11:50:35Z").

### C · Review and installation provenance

- **Implementation.** OpenAI Codex wrote the r2 revision (resumed as r2b with workspace write).
- **Review.** A cross-family review by Google Gemini (neon, read-only) returned ACCEPT, with all eight checks SOUND and nothing to fix before installation. File: `census-judge-005-review-001/REVIEW.md`, SHA-256 `0e3c47ba1088af15fb2c645a07b5123dde28ef53b73a9b45c7cdeb5d24cfcc6c`.
- **Orchestrator reruns before installation.**
  - The unit suite: `Ran 48`, OK.
  - The exhaustive comparison: 73,728 combinations, 16,184 within limits, 20,872 missing a reference, exit 0.
- **Installation.** `install/update-judge-005.sh` was run at 2026-12-16T14:42:28Z with exit 0; the log is at `census-judge-005/install/install-run-console.txt` (SHA-256 `a32bce83b7f6572f28d636e103c30a2a75590b6aec8851c4cdb42c6e1ccbb6a9`). The rehearsal row SHA-256 was checked against `550ecc0dc4c39c35b162dda615eec002d89cdef4f3d2476806b503a363d6b59b`: match.

### D · Offline counts from the delivery report

- **Equivalence with judge-004 r2.** 768 seeded tasks, including 1,536 timing and 1,455 drive comparisons.
- **Controls.** 98 current controls (196 timing and 196 drive comparisons) and 89 archived controls (178 and 178).
- **Exhaustive search.** 73,728 two-wire combinations matched an independent linear search.
- **Mutations.** 65 of 65 single edits were caught.
- **Runner.** 19 of 19 runner tests passed.
- **Not run.** None of this is a live sigrok run. The live table follows.

### E · Live regression (installed judge), appended 2026-12-16T14:45:45Z

Each status reads overall / payload / timing [low, high, span] / drive. The installed `judge/judge-005.py` (`bf75f2c1…`) ran every control. Expected values are from `cases/ir_rc5/judge/controls/expected.json`, SHA-256 `f33b682f…3230`. Source: `operations/prep/ir_rc5/LIVE-REGRESSION-installed.tsv`.

| UTC | ID | Control | Expected | Observed | Exit | Evidence path | Verdict SHA-256 |
|---|---|---|---|---|---|---|---|
| 2026-12-16T14:43:21Z | ir_rc5 | known-good | PASS / PASS / [P,P,P] / P | PASS / PASS / [P,P,P] / P | 0 | `operations/prep/ir_rc5/controls-run4-installed/known-good/verdict.json` | `0363baa42a007d0dfdaeadae14b6b8fc4a433dbdf0bca4ac552689b218a6dfbd` |
| 2026-12-16T14:43:19Z | ir_rc5 | idle | FAIL / FAIL / [F,F,F] / F | FAIL / FAIL / [F,F,F] / F | 1 | `operations/prep/ir_rc5/controls-run4-installed/idle/verdict.json` | `60b57972f06b2103c55cd0521f6ca62f17ac35b0ab0ae5eb1bc808c7ef4c6179` |
| 2026-12-16T14:43:54Z | ir_rc5 | wrong-payload | FAIL / FAIL / [P,P,P] / P | FAIL / FAIL / [P,P,P] / P | 1 | `operations/prep/ir_rc5/controls-run4-installed/wrong-payload/verdict.json` | `1fbf8d34a33ef3bf29b803c46ed853047cce27fa27f1a84830777216d0a4d074` |
| 2026-12-16T14:43:14Z | ir_rc5 | drive-late | FAIL / PASS / [P,P,P] / F | FAIL / PASS / [P,P,P] / F | 1 | `operations/prep/ir_rc5/controls-run4-installed/drive-late/verdict.json` | `5c394347c3bb29f547105160d7695bd134db28040b10db09cd8d53c31320f29e` |
| 2026-12-16T14:43:16Z | ir_rc5 | drive-oe-release | FAIL / PASS / [P,P,P] / F | FAIL / PASS / [P,P,P] / F | 1 | `operations/prep/ir_rc5/controls-run4-installed/drive-oe-release/verdict.json` | `6180bd8cdd1319e40318acc44bbe0339a668664925ed36237fbd90344044bdb3` |
| 2026-12-16T14:43:24Z | ir_rc5 | timing-high-gap-half | FAIL / PASS / [P,F,P] / P | FAIL / PASS / [P,F,P] / P | 1 | `operations/prep/ir_rc5/controls-run4-installed/timing-high-gap-half/verdict.json` | `2adc82ca2c6b770e6e5ba827c90adc557bf6e2b8043eb94b7a4425d2e537bfe6` |
| 2026-12-16T14:43:26Z | ir_rc5 | timing-high-near-long-full | FAIL / FAIL / [P,F,P] / P | FAIL / FAIL / [P,F,P] / P | 1 | `operations/prep/ir_rc5/controls-run4-installed/timing-high-near-long-full/verdict.json` | `708a0788e874f402c05e7828d5751b5bc542011a1eaf06df28e0bcf57c0520b1` |
| 2026-12-16T14:43:29Z | ir_rc5 | timing-high-near-short-full | FAIL / FAIL / [P,F,P] / P | FAIL / FAIL / [P,F,P] / P | 1 | `operations/prep/ir_rc5/controls-run4-installed/timing-high-near-short-full/verdict.json` | `b02e035eeec0ddc2cd320414ea88158a7faa549633e598424216074bf695309c` |
| 2026-12-16T14:43:31Z | ir_rc5 | timing-high-short-half | FAIL / PASS / [P,F,P] / P | FAIL / PASS / [P,F,P] / P | 1 | `operations/prep/ir_rc5/controls-run4-installed/timing-high-short-half/verdict.json` | `90d0e8de18a85aee21bd38874ba207882a069f2683f9ae39acb5a1e7dd8fd673` |
| 2026-12-16T14:43:34Z | ir_rc5 | timing-low-gap-half | FAIL / PASS / [F,P,P] / P | FAIL / PASS / [F,P,P] / P | 1 | `operations/prep/ir_rc5/controls-run4-installed/timing-low-gap-half/verdict.json` | `09fb9907cf004556e9396c0063ad9363a723b2b18df147ff7ec18c14a2915df4` |
| 2026-12-16T14:43:37Z | ir_rc5 | timing-low-near-long-full | FAIL / FAIL / [F,P,P] / P | FAIL / FAIL / [F,P,P] / P | 1 | `operations/prep/ir_rc5/controls-run4-installed/timing-low-near-long-full/verdict.json` | `e74d354c9e49dad1df91888c604e6377d69797c16357ac303404c6e2a80b73ad` |
| 2026-12-16T14:43:39Z | ir_rc5 | timing-low-near-short-full | FAIL / FAIL / [F,P,P] / P | FAIL / FAIL / [F,P,P] / P | 1 | `operations/prep/ir_rc5/controls-run4-installed/timing-low-near-short-full/verdict.json` | `c0e0ce072d2d7680a2d04644480cd0c29d9f21abf692cf5f91291bc36312f29a` |
| 2026-12-16T14:43:42Z | ir_rc5 | timing-low-short-half | FAIL / PASS / [F,P,P] / P | FAIL / PASS / [F,P,P] / P | 1 | `operations/prep/ir_rc5/controls-run4-installed/timing-low-short-half/verdict.json` | `e5d496ce37f94603aa03b2de2fa5fbe2b5a32acf8000f63ada57ef5675bdd1e6` |
| 2026-12-16T14:43:44Z | ir_rc5 | timing-span-extra-edge | FAIL / PASS / [P,F,F] / P | FAIL / PASS / [P,F,F] / P | 1 | `operations/prep/ir_rc5/controls-run4-installed/timing-span-extra-edge/verdict.json` | `9cefa1229cfc5a46213a346a158ad2611a0f62811f9fe1eda3836d3c4a199fd7` |
| 2026-12-16T14:43:47Z | ir_rc5 | timing-span-long | FAIL / PASS / [P,P,F] / P | FAIL / PASS / [P,P,F] / P | 1 | `operations/prep/ir_rc5/controls-run4-installed/timing-span-long/verdict.json` | `f5c0fce830730a918ee879276b9d179ef59f9e5e8ef3e30ab03c1ca3f4774c62` |
| 2026-12-16T14:43:49Z | ir_rc5 | timing-span-missing-edge | FAIL / PASS / [F,P,F] / P | FAIL / PASS / [F,P,F] / P | 1 | `operations/prep/ir_rc5/controls-run4-installed/timing-span-missing-edge/verdict.json` | `cbb1de853ec449439084f6e4bae3776d63cb3620539c16cde6b9fa2c262b32d7` |
| 2026-12-16T14:43:52Z | ir_rc5 | timing-span-short | FAIL / PASS / [P,P,F] / P | FAIL / PASS / [P,P,F] / P | 1 | `operations/prep/ir_rc5/controls-run4-installed/timing-span-short/verdict.json` | `68116d22fd1721523c51ec82fce218277bd454644050a45f3257ce50aa7cb7e0` |

Result: 17 of 17 controls match their expected statuses. The packet's controls are this run's. Packet SHA-256 `cd78a6a16129f7c4d84adcd13645b3934fa85f533737921b022a69cc20cfd341` (202 files; `census.py manifest ir_rc5`, exit 0). `validate_packet` and the plan-only check both exited 0.

**Earlier runs, kept.** All earlier outputs are kept unchanged under `operations/prep/ir_rc5/`.

- **Run 1** (the delivered bytes, through a wrapper that only set the installed path constants): all 17 controls faulted on an unsupported `description` field in the span check. The task generator was corrected. Outputs: `superseded-controls/judge005-fault-description-*`.
- **Run 2** (same bytes): 15 of 17 matched. The two span-scaling controls (`timing-span-long`, `timing-span-short`) still decoded, so their payload check passed where FAIL had been predicted. Their span check failed as predicted. This is a recorded prediction miss. Before run 3 was started, `expected.json` was revised once to payload PASS for those two controls. Outputs: `superseded-controls/judge005-run1-surprise-*`.
- **Run 3** (same bytes, wrapper): 17 of 17. Outputs: `controls-run3-wrapper/`, `LIVE-REGRESSION.tsv`.
- **Run 4** (the table above, installed path, no wrapper): identical to run 3 except request names, deadlines and intermediate hashes. Sigrok output and `pads.vcd` are byte-identical.
- **judge-004 controls**: retired to `superseded-controls/judge004-*`.
