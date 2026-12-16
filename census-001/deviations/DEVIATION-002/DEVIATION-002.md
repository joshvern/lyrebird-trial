# DEVIATION-002 · Census judge extended before the draw

We extended the census judge **before the draw** with three optional, generic check features and stricter
checking of the task file. A census profile that does not use the new features, and that is well formed, is
graded exactly as before. We made the change because the previous judge could not express the cited timing
limits of many protocols in the pool. The PREREG makes such a case UNGRADABLE unless the missing check is
implemented, sealed and controlled before release. Unlike DEVIATION-001, this change **can** make an individual
check easier to satisfy, because a window or a set of ranges narrows what is measured. The safeguards are listed
below, and the census report will print every window and range used, case by case.

| Item | Value |
|---|---|
| Registered judge `judge-002.py` | `8d3ddda2ae503f3b7097433b5ab4426c7e3b7e6c42b38040b687808a008fa8b7` |
| `judge-003.py` (DEVIATION-001; kept for the UART rehearsal) | `54e269d5a4d012b9896ca19809f0a1a46759002c3b1a1a3dd74f1131b68ba176` |
| Extended judge `judge-004.py` (second build, used for all eight cases) | `a47be7860ae473910702cdbbea1c070635f5b7107304a8b47ab3d79ddbc1f47d` |
| Unified diff `judge-003-to-004.diff` | `2898e45261f25c27572a46ff7e60a84a64219e79ba33c21ce18fd04ebe24175e` |
| Revision record `revision-004.json` | recorded 2026-12-16 08:02:12 UTC |
| First build `judge-004-r1.py` (superseded before publication) | `8ba87fdef44517904cc5f62317981de06b26e7dcd72871ff9a786d8d9d74ca74`, recorded 07:34:55 UTC |
| Registered beacon round for the draw | 6732926, 2026-12-16 11:00:00 UTC |
| Cases affected | All eight census cases. No case had been drawn, prepared, released or graded. |
| Not affected | The blind trial; the UART rehearsal (kept on judge-003); the ten registered files, including the pool, the draw procedure and the pre-draw predictions |

The RFC 3161 timestamp in this folder shows that these files existed before the draw round (see "Verify"). The
recording times above are our own clock; the timestamp is the outside evidence.

## The rule this follows

`census-001/PREREG.md`, the freeze rule: "A harness/profile change after freeze is a dated deviation with
before/after hashes and affected cases, never a silent repair. Keep failed attempts and original evidence."
"Judge and autonomous credit", item 4: every applicable timing and drive limit is checked with its source;
"No tolerance is invented from a nominal." Item 5: "Unsupported profiles must be implemented, sealed and
controlled before release, or the drawn case is UNGRADABLE."

## Why judge-003 could not express many cited limits

The capture starts at the START command with every pin released, and released pins read 1. judge-003 measured
`pulse_width`, `edge_period` and `setup_hold` over the whole capture. So:

1. On any line that idles low, the chip's first drive creates a 1→0 edge that is not part of the protocol,
   and the idle time before the message became a measured "pulse" that a two-sided limit fails.
2. Gaps between frames of a multi-frame message were measured as pulses too.
3. One `[min, max]` range per check cannot express protocols whose valid symbols have several widths
   (for example Manchester half and full bits, Morse dots, dashes and gaps).
4. A limit on the spacing of pulses that alternate between two wires could not be measured at all.

A Google Gemini review of our case-preparation instructions found points 1 and 2 against the code.

## What changed

| Feature | Applies to | Meaning |
|---|---|---|
| `start_ns`, `end_ns` window | `pulse_width`, `edge_period`, `setup_hold` | Only complete pulses, edges and clock edges inside the window are measured, nanoseconds from the start of the START command; endpoints inclusive. A window outside the capture is a harness fault. |
| `bounds_ns` | `pulse_width` | A list of `[lo, hi]` pairs replacing `min_ns`/`max_ns`, each with `0 ≤ lo ≤ hi` and `hi > 0`; a width passes if it lies in any pair; the matched pair is recorded. |
| `wires` | `edge_period` | Edges of several wires merged in time order (simultaneous edges count once), replacing the single `wire`. |
| `minimum_count` | `setup_hold` (already on the other two) | The least number of clock edges that must be measured. |
| `scope` record | any check using the fields above | The verdict lists the window, the ranges or limits, the wires, the count in force, how many pulses or edges lay outside or across the window, and how many simultaneous edges were merged. |
| Stricter task checking | all timing checks | Before anything is measured, each check must name only fields its kind uses; counts must be positive integers; levels must be 0 or 1; limits must be finite numbers in order; NaN and infinity are refused. A malformed check is a harness fault, never a grade. |

Nothing else changed: payload matching, the UART check, drive checks, the decoder, queue, deadlines, status
aggregation and the other outputs are the same code. The runner now selects judge-003 for the UART rehearsal
and judge-004 for every drawn case, binds both judges and both diffs by hash, and records DEVIATION-001 and
DEVIATION-002 in each census row.

## Why there are two builds

OpenAI Codex wrote the first build. It was installed in the census run at about 07:45 UTC and passed the live
regression below. A Google Gemini review then found three must-fix defects, all places where a malformed
profile would pass instead of faulting: a `minimum_count` of 0 let an empty window pass, a negative lower range
bound was accepted, and fields placed on a check kind that does not use them were silently ignored. It also
asked for the `scope` record and for fuller disclosure in this note. Codex wrote the second build to those
dispositions; it replaced the first before any case existed. The first build is published here as
`judge-004-r1.py`.

## Safeguards on the new features

- **Visible to the author.** Every window and range used in a drawn case is stated on that case's author sheet,
  together with the schedule it relies on (for example "drive every line from no later than T1 after START";
  "the message starts no earlier than T2"). Nothing about grading is hidden.
- **Cited.** Every range comes from the cited document's limits; a schedule time that is our own convention is
  labelled as one. No tolerance is invented from a nominal value.
- **No silent exclusion.** `minimum_count` must equal the exact number of pulses, edge pairs or clock edges the
  correct message has inside the window, so a pulse pushed across a window edge fails the count. The `scope`
  record shows what was left out.
- **Controlled.** Before release each case needs a waveform that violates each check *inside* its window and is
  graded FAIL, besides the known-good, idle and wrong-payload controls. With several ranges, one control puts a
  width in the gap between them; with merged wires, one control breaks a cross-wire spacing.
- **Reviewed.** A reviewer from a different model family than the case preparer checks the sheet, the profile
  and the controls, including that no window, range or count makes a check vacuous.
- **Reported.** The census report lists each case's windows, ranges and the number of intervals measured.

## Checks run before publication

- **Equivalence when unused.** On 768 generated captures and tasks without the new fields (seed 6732926004) and
  on the five retained UART controls, judge-003 and the second build gave identical parser, converter,
  annotation, timing and drive results, including identical exceptions. None of these 773 tasks was malformed.
- **What the stricter checking changes.** On 20 deliberately malformed tasks without new fields (bad counts,
  missing or reversed limits, bad levels, unknown fields), judge-003 passed 13 and failed 7; the second build
  refuses all 20 as harness faults.
- **Live regression.** The five UART controls went through the live sigrok queue (sigrok-cli 0.7.2,
  libsigrokdecode 0.5.3) under each build: the first at 07:45:34 to 07:45:46 UTC, the second at 08:11:13 to
  08:11:26 UTC. Under both, every check object, measurement and failure list equals judge-003's. These controls
  use the UART check in retained-capture mode only; the new features are tested offline.

| Control | Decoded bytes (hex) | Payload | Timing | Drive | Overall |
|---|---|---|---|---|---|
| Known-good | 06 55 02 01 3C C5 | PASS | PASS | PASS | PASS |
| Wrong first byte | 07 55 02 01 3C C5 | FAIL | PASS | PASS | FAIL |
| Short bit cell | 06 55 02 01 3C C5 | PASS | FAIL | PASS | FAIL |
| Released stop bit | 06 55 02 01 3C C5 | PASS | PASS | FAIL | FAIL |
| Flat idle line | none | FAIL | FAIL | NOT RUN | FAIL |

- **Feature tests.** 32 offline tests: violations inside a window fail and outside it are ignored, exact
  boundaries, a range missed by 1 fs either way, the idle-low takeover edge, inter-frame gaps, several ranges,
  merged wires, the `scope` record, and every malformed field the review named.
- **The tests can fail.** Nineteen deliberately broken copies of the second build (for example ignoring a window
  start or end, accepting any width, dropping one merged wire, allowing a zero count, ignoring a misplaced field,
  hiding exclusions) were each caught.
- **Patch reproduces the extension.** Applying the diff to judge-003 with zero fuzz gives judge-004 byte for byte.
- **Retained attempts.** Four test runs of the first build failed or ran no tests before being fixed (a comparator
  that stopped on an existing UART exception, a mutation anchor that matched twice, a link check run too early, a
  test module run directly). The first session for the second build had no write access and stopped without
  changing anything. All are kept.

The full evidence will be published with the census report and is kept unchanged until then.

## Who did what

- Decided by the census organizer, the project's orchestration agent (Anthropic Claude), under the project
  owner's standing instruction of 2026-12-15 to make every non-hardware decision.
- Both builds, their tests and the runner changes were written by OpenAI Codex.
- Google Gemini reviewed the first build (accept with fixes; three must-fix findings, all adopted).
  Gemini then re-reviewed the second build against its own findings: all nine resolved, no change in result on
  any well-formed earlier task, no new way to pass a check that should fail, no crash path on well-formed input
  (accept, with three note-wording items in our internal record, all applied).
- The organizer agent (a different family from the author) set the dispositions, reviewed both diffs, reran the
  tests, installed both builds and ran both live regressions.

## Verify

```sh
sha256sum -c SHA256SUMS
patch --fuzz=0 -o judge-004.check.py ../DEVIATION-001/judge-003.py judge-003-to-004.diff && sha256sum judge-004.check.py
openssl ts -verify -in SHA256SUMS.freetsa.tsr -data SHA256SUMS \
  -CAfile ../../receipt/cacert.pem -untrusted ../../receipt/tsa.crt
```

The third command checks the FreeTSA token over `SHA256SUMS`; the certificates are those already published in
`census-001/receipt/`. `openssl ts -reply -in SHA256SUMS.freetsa.tsr -text` prints the time.
