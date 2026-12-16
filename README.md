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
failures and NOT ATTEMPTED. It is an initial snapshot: ticket 1 is NOT ATTEMPTED
because its isolation audit failed; later outcome cells are blank until recorded.
Blank means pending, never PASS. Preserve earlier records when adding results;
close every remaining row as NOT ATTEMPTED with a reason if the trial ends early.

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
Census results are never combined with this trial's.
