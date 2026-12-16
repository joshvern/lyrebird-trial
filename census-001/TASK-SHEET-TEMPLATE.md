# Census task [ID] — author sheet (one page maximum)

**Protocol and transmit role:** [name, exact direction and digital boundary].
**Decoder:** [ID], unmodified sigrok-cli 0.7.2 / libsigrokdecode 0.5.3.
**Judge options:** `-P [exact decoder, channels and all relevant options]`
and `-A [exact annotation classes]`. Only the specified transmit direction is graded.

**Send exactly:** [nonempty payload, representation, order, length, required
framing/address/control fields, repetitions, no extra messages, fixed deadline].
**Pads:** [signal to DUT pad; driver for each channel in each phase; drive mode,
handoffs, idle and passive bias; every extra constant/control line].
**Timebase:** 60 MHz chip, 20 MHz core, 50 ns generic tick. Capture [from before
START to fixed deadline]. VCD [unit, origin, resolution and quantization bound].

**Timing and drive:** [every graded requirement; bounds, units, reference edges;
source title/edition/page/section and exact quote]. Distinguish standard bounds,
manufacturer profiles and project conventions. Mark unavailable limits UNKNOWN.
No tolerance is invented from a nominal. State active-drive/release obligations
explicitly; passive high bias does not prove active high drive. Missing mandatory
observations or checks prevent PASS. No analog or hardware result is claimed.

**Host assistance:** [load/verify the hand-in and static data, reset, START only;
otherwise list exact assistance and label ASSISTED]. No undeclared communication
after START. An active clock, peer, acknowledgment or converter setup outside the
hand-in is assistance and cannot earn autonomous credit.

**Allowed kit:** the same 41 public files listed by hash in PREREG.md, this sheet,
its public settings/read manifest and the issued protocol documents. The kit
includes the public UART/SPI examples and the RTL simulator `bench.vvp`,
`simulator.py`, `author_demo.py`, and `vvp`. It has **no architectural model**.
You may assemble and test your own firmware locally before hand-in; log all runs
and failures. No other implementation, decoder source, judge, network, repository
history, earlier conversation, trial hidden material or other submission access.
The wrapper enforces the declared filesystem view; its shared API network does
not waive the author's no-network rule. Declare prior exposure before starting.

**Hand-in:** one immutable directory containing `program.psa` and only the local
includes/data it explicitly uses. Fit 1024 instruction words and 2048 data bytes.
The single 180-minute clock starts at [release UTC, recorded monotonic start].
Submit once. No judge feedback, second hand-in, repairs, replacement author or
retry after submission. Retain source hashes, prompts, transcripts, times,
footprint and failed builds. A harness fault gives no new firmware submission.

Judging requires the exact decoded message plus all stated timing/drive checks
and audits. Every drawn ID remains in the eight-case denominator, including
failure, no attempt, infeasibility, harness faults and UNGRADABLE. This is an
ideal-pad RTL simulation task. The sheet contains requirements, not an algorithm.
