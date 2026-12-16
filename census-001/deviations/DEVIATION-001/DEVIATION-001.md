# DEVIATION-001 · Census judge revised before the draw

The registered census judge could not grade any census case, so we replaced it with a minimally changed
revision **before the draw**. The conditions for a PASS are unchanged. What changes is reachability: under the
registered judge every census case would stop before any grade, and under the replacement it is graded by the
same checks. Among inputs the registered judge could grade, no outcome becomes a PASS; the only outcome changes
turn a harness fault without a verdict into an explicit FAIL or a NOT RUN. This note and the files beside it
(including the complete diff, `judge-002-to-003.diff`) give the reason, the hashes, the checks we ran and the
review record.

| Item | Value |
|---|---|
| Registered judge `judge-002.py` (named in `census-001/PREREG.md`, "Frozen design and judge") | `8d3ddda2ae503f3b7097433b5ab4426c7e3b7e6c42b38040b687808a008fa8b7` |
| Replacement `judge-003.py` | `54e269d5a4d012b9896ca19809f0a1a46759002c3b1a1a3dd74f1131b68ba176` |
| Unified diff `judge-002-to-003.diff` | `009979dd42576f787cdf87efbe0f90142408ac89a3f3e98febbbc818e553b6e6` |
| Hashes recorded | 2026-12-16 03:48:39 UTC |
| Registered beacon round for the draw | 6732926, 2026-12-16 11:00:00 UTC |
| Cases affected | All eight census cases. No case had been drawn, prepared, released or graded. |
| Not affected | The blind trial; the census rules, pool, draw procedure and every graded requirement |

The RFC 3161 timestamp in this folder shows that these files existed before the draw round
(see "Verify" below).

## The rule this follows

`census-001/PREREG.md`: "A harness/profile change after freeze is a dated deviation with before/after hashes and
affected cases, never a silent repair. … No post-submission change to a profile, timing/drive bound, or payload
adapter may relax a graded requirement to upgrade an observed FAIL to a PASS. If a pre-sealed judge bug is later
found, report both the original sealed-judge outcome and the audited deviation separately."

## Why the registered judge cannot run

`judge-002.py` was written for the census calibration run and kept two of that run's limits:

1. A fixed wall deadline, `2026-12-16T00:07:13+00:00`. After it, every invocation stops with
   "task wall deadline reached" before writing a verdict. Every census case falls after it.
2. Output and queue paths fixed to the calibration directory. Census evidence lives elsewhere, and the
   output guard refuses it.

The sealed judge's outcome for every census case is therefore known now: it stops before grading. The census
report will state this once for all eight cases, as the PREREG's last sentence above asks, next to the
judge-003 result for each case.

## What changed

Line numbers refer to the hunk headers of the diff.

| Diff hunk | Change | Effect on grades |
|---|---|---|
| `-20`, `-35` | Paths: the judge finds the census tree and the existing sigrok queue; the output guard accepts outputs under the census run root. | None. |
| `-254`, `-271`, `-330`, `-373` | The fixed calibration deadline is removed. Every run must now pass `--wall-deadline-utc` with an explicit UTC offset; the value is stored in the verdict and checked by the same stop logic. It bounds the organizer's grading run, not the author: the 180-minute author clock is separate and unchanged. | Makes grading reachable after 00:07:13 UTC (judge-002 would stop every census case before a grade); the pass criteria are unchanged. |
| `-397` | The queue service reads only from its own directory tree, so a byte-for-byte copy of the waveform is placed in the queue's input folder. A reused queue result must still match the decoder options and the waveform's SHA-256. | None. |
| `-35`, `-67`, `-90`, `-120`, `-447` | A capture with no observable interval (an empty VCD, a pad table with no header, or a trace with fewer than two events or zero duration) now yields payload **FAIL** and overall **FAIL**, with timing and drive NOT RUN and the reason recorded. Under judge-002 these inputs raised an error and ended as a harness fault without a verdict. Malformed captures still end as harness faults. | Harness fault → FAIL. |
| `-231` | A flat, initialized UART line under a message-scoped drive check has no start edge. judge-002 raised an error looking up the message interval; judge-003 records drive NOT RUN with a reason. The payload and timing checks still run and still fail. | Harness fault → NOT RUN for that check; the overall grade is FAIL because payload fails. |

### Why no new branch can award a PASS

- The check-status calculation is the same line in both judges (judge-002 line 446, judge-003 line 468):
  FAIL if any check is FAIL; otherwise NOT RUN if any check is NOT RUN; PASS only if every check passes.
  A NOT RUN therefore never produces a PASS. In both judges the next lines then override the result to
  NOT RUN when the task's host help is unclassified or assisted.
- Every new branch in the diff ends in FAIL, NOT RUN or an error. None sets PASS, and no comparison,
  tolerance, decoder option, adapter, timing or drive limit is edited.
- The direction of the change is against us. If an empty capture came from a fault in our own simulation
  harness rather than from the author's firmware, judge-003 records FAIL where judge-002 recorded a harness
  fault. A simulator that exits with an error still ends as a harness fault, as before.

## Checks run before publication

All on the UART calibration controls from the census preparation, through the live sigrok queue
(sigrok-cli 0.7.2, libsigrokdecode 0.5.3). The UART rehearsal is not one of the eight census cases.

| Control | Decoded bytes (hex) | Payload | Timing | Drive | Overall |
|---|---|---|---|---|---|
| Known-good | 06 55 02 01 3C C5 | PASS | PASS | PASS | PASS |
| Wrong first byte | 07 55 02 01 3C C5 | FAIL | PASS | PASS | FAIL |
| Short bit cell | 06 55 02 01 3C C5 | PASS | FAIL | PASS | FAIL |
| Released stop bit | 06 55 02 01 3C C5 | PASS | PASS | FAIL | FAIL |
| Flat idle line (graded for the first time; an earlier attempt stopped before a verdict) | none | FAIL | FAIL | NOT RUN | FAIL |

- **Same grades as the registered judge.** For the first four controls, judge-002's recorded verdicts and
  judge-003's new verdicts agree on every annotation, check, measurement, failure reason and overall grade
  (4 of 4 comparisons PASS, 0 errors). Every field that differs is listed in the comparison file: the
  judge's own hash, paths, queue request names, the deadline, hashes of intermediate files (plan, request,
  assembly outputs) and, for the known-good control, the evidence mode and the simulator-only artifacts. judge-002
  had graded that control from a fresh RTL simulation; judge-003 replayed the archived pad table from that
  run, whose hashes match. No new RTL simulation was run for this check.
- **The comparison can fail.** A deliberately weakened copy of judge-003 that accepts any decoded sequence
  of the right length awarded PASS to the wrong-first-byte control. The same comparison rejected it on
  payload status, overall status and process exit.
- **Patch reproduces the replacement.** Applying the diff to judge-002 with zero fuzz gives judge-003
  byte for byte.
- **Empty inputs.** Five empty-input forms each produced an explicit payload FAIL.
- Interface checks of the new deadline argument (missing, no time zone, already expired) and of the
  output and queue guards all behaved as written.

The full evidence (raw verdicts, decoder outputs, queue receipts, field-by-field comparisons, commands and
exit codes) will be published with the census report. It is kept unchanged until then.

## Who did what

- The change was decided by the census organizer: the project's orchestration agent (Anthropic Claude),
  acting under the project owner's standing instruction of 2026-12-15 to make every non-hardware decision.
- The replacement judge and its checks were written by the census preparer (OpenAI Codex).
- The diff was reviewed by the organizer agent, a different model family from the preparer: it accepted the
  code and asked for this note to state the harness-fault-to-FAIL direction, which the preparer's draft did
  not. The organizer rewrote this note for outside readers from the preparer's draft; that draft is kept
  unchanged with the census evidence.
- A fact-check of this note against the code and evidence by the preparer's model family (OpenAI Codex,
  read-only) rejected the first version: it had said the change could not turn any result into a PASS, which
  overstates it, because removing the expired deadline makes grading reachable at all. The wording above is
  the corrected version; the reviewer's four smaller findings were also applied.
- A Google Gemini reviewer (`gemini-4-neon-high`; read-only, no commands, no network) reviewed the
  census rehearsal packet together with this diff and accepted both: all five of its checks passed, and it
  found every change confined to the deadline, storage and idle/empty handling, with no change to payload
  matching, timing, drive or status aggregation. A first run of the same review also accepted, but our
  intake tool refused it because the reviewer wrote its model name in a different form than the job record;
  the prompt was corrected to name the exact identifier and the review was run again. The reviewer noted
  that, within its kit, the empty-capture branch could be checked only by reading the code; the five
  empty-input probes listed above exercised it.

## Verify

```sh
sha256sum -c SHA256SUMS
patch --fuzz=0 -o judge-003.check.py judge-002.py judge-002-to-003.diff && sha256sum judge-003.check.py
openssl ts -verify -in SHA256SUMS.freetsa.tsr -data SHA256SUMS \
  -CAfile ../../receipt/cacert.pem -untrusted ../../receipt/tsa.crt
```

The third command checks the FreeTSA token over `SHA256SUMS`; the certificates are the ones already published
in `census-001/receipt/`. `openssl ts -reply -in SHA256SUMS.freetsa.tsr -text` prints the time.
