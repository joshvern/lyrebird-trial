# Lyrebird, a PinScript protocol emulator

Author: Joshua Vernazza.

This repository records the outside-judge trial's sealed draw and commitments.
The NIST Randomness Beacon 2.0 pulse at **2026-12-14T00:00:00Z** fixes all
21 tickets and their order. The full entry is planned for release around
2027-01-08.

`scripts/reproduce_draw.py` is a newly written reproduction script, not the
original registration script, whose bytes are committed by hash in
`commitments/registration.json`. `draw/DRAW.json` omits the original receipt's
private location fields.

Re-run the draw with Python 3.8 or newer, using only the saved files:

```sh
python3 scripts/reproduce_draw.py
sha256sum -c SHA256SUMS
```

The script checks the original table bytes, pulse timestamp, and every recorded
ranking key and ticket. It makes no network requests. [The draw rule](DRAW-RULE.md)
specifies the byte encoding. The saved beacon record includes its signature;
the script reproduces the draw but does not authenticate that signature.

[Commitments](commitments/README.md) bind withheld files without revealing their
contents. At disclosure, compare a file's SHA-256 with its ordinary commitment,
or recompute its salted commitment using the disclosed nonce, label, and filename.
For example, `sha256sum revealed-file` hashes the exact file bytes. Local
timestamps and hashes alone do not establish when a file existed; chronology
and isolation remain subject to audit.

[The results table](results/results.csv) retains all 21 positions, including
failures and NOT ATTEMPTED. All 21 are recorded; the last three on 2026-12-16.
The final count is 5 PASS, 3 FAIL and 13 NOT ATTEMPTED. Of the 13, seven named
documents are sold, behind a login or no longer served by their publisher; three
are harness defects of ours (ticket 1's automatic log audit, ticket 20's parity
rule and ticket 21's pair check); one reached the pre-registered wall-time cap
(dcf77); one sheet review was rejected after its one rework (sle44xx); and one
named document gives no wire timing (maple_bus). Each row gives its reason.
By rule period, as two amendments commit: tickets 1 and 2, under the original
checklist, gave 0 PASS, 1 FAIL and 1 NOT ATTEMPTED; tickets 3 to 21, under the
[visible checks](amendments/AMENDMENT-visible-checks.md), gave 5 PASS, 2 FAIL and
12 NOT ATTEMPTED. Within those, tickets 3 to 6 gave 0 PASS, 1 FAIL and 3 NOT
ATTEMPTED, and tickets 7 to 21, where the peer also saw the reviewer's checklist
([part 2](amendments/AMENDMENT-reviews-and-sources.md)) and part 4's edition
reading applied, gave 5 PASS, 1 FAIL and 9 NOT ATTEMPTED. Part 4 was applied
before its adoption, to tickets 7 and 8. Both passed.
Earlier records were preserved as results were added.

[Amendments](amendments/) record rule changes adopted after the draw:
[author confinement](amendments/AMENDMENT-confine.md) from ticket 2,
[visible checks](amendments/AMENDMENT-visible-checks.md) from ticket 3, and
[review reruns, peer checklist, document availability and editions](amendments/AMENDMENT-reviews-and-sources.md)
from tickets 3 and 7. None changes the draw, the commitments, the grading code
or an earlier result. The third was written after ticket 3's second review was
rejected, and declares in advance five tickets whose named documents are sold
or behind a login as NOT ATTEMPTED.

[Census round 1](census-001/PREREG.md) is a separate, pre-registered census:
eight sigrok decoder IDs, to be drawn from a fixed pool of 26 by drand round
6732926 (2026-12-16 11:00 UTC). The ten-file registration is commit `9110780`.
[Its receipts](census-001/receipt/README.md) show that the registration was public
more than four hours before that round, and record two operators' confirmations.
[DEVIATION-001](census-001/deviations/DEVIATION-001/DEVIATION-001.md) replaces the
registered census judge before the draw, because it had a fixed deadline that had
already passed; pass conditions are unchanged, and the change, its checks and two
reviews are timestamped there.
[DEVIATION-002](census-001/deviations/DEVIATION-002/DEVIATION-002.md) extends the
census judge before the draw with optional timing windows, several allowed pulse
ranges and merged wires, and refuses malformed checks; a profile that uses none of
them is graded as before. Unlike DEVIATION-001 this can narrow what a check
measures; the note lists the safeguards, both builds and their reviews, with a
timestamp before the draw.
[The draw](census-001/draw/README.md) used round 6732926 as registered. Two
operators verified the round independently and produced the same 26-ID
permutation. The eight decoders, in report order, are graycode, ir_rc5, lpc, iec,
st7735, dmx512, spdif and parallel. In the published records, local paths are
replaced by repository paths; each changed file is listed with both hashes.
RFC 3161 tokens cover the original draw record and the folder.
[DEVIATION-003](census-001/deviations/DEVIATION-003/DEVIATION-003.md) adds
two interval checks to the census judge after the draw and before any affected
case was released: a message-span check for ir_rc5 and an edge-delay check for
lpc. No existing check or pass condition changed. lpc then became UNGRADABLE, so
ir_rc5 is the only case judged with the revision. The note gives both builds, a
cross-family review, the installation record and the control results under the
installed judge, with a run whose prediction missed.
[The dispositions](census-001/dispositions/DISPOSITIONS.md) record why spdif, iec
and lpc are UNGRADABLE before release, with two cross-family reviews and our
appended replies. The lpc decision came after the draw, so the census report will
also give the counts as they would be with lpc counted FAIL. Three UNGRADABLE
meets a registered trigger: the census is not expanded until the profile and
capture pipeline is fixed. Each folder's SHA256SUMS carries an RFC 3161 token.
Census results are never combined with this trial's.
