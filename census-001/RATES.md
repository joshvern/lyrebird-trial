# Transmitter rates and lines — census 001

This is the rate and line screen registered before the draw. It covers all 27 IDs
in the corrected candidate pool. The input pool SHA-256 is
`3ac9f3f6df48b8405b47f6bebc274e7346f3c2ec382b0b4a42a5c0a26f3294f3`.
There are 19 FEASIBLE, 1 INFEASIBLE and 7 UNKNOWN results. The final pool has
26 IDs. Its SHA-256 is
`0c97429c0bfc8a37ef47e5d6f13a12b3c95b97a273ee7cd487f4e7a5d746d038`.

The exact source quotations, URLs, editions and page/section locations are in
[RATES.tsv](RATES.tsv). Each source is labelled primary or secondary. A manufacturer
application note is primary evidence of that manufacturer's described profile;
it is not labelled as the original protocol standard. Search-index-only evidence
and table-extraction limits are disclosed. Searches used protocol, standard and
part names. No project or entrant search was used.

## Capability and meaning of the screen

The supplied public build uses a 60 MHz chip clock and a 20 MHz core. The generic
CPU/lane tick is 50 ns. For this screen, the generic minimum interval between
output transitions is 50 ns. A two-phase square clock on that grid is at most
10 MHz. This is the registered screening convention, not a new
measurement or a universal upper limit on the chip's fast front end.

There are 15 physically routable transmit pads: UO1–UO7 and UIO0–UIO7.
Configuration SPI uses UO0 and UI0–UI2; the other UI pins are not counted as transmit pads.
The CPU can directly control eight UIO pins. The one lane offers CLK, D0–D3 and
FRAME, six signal slots. Copies of one slot on several pads are not independent
data sources. A constant or control signal can consume another pad.

These facts were rechecked against the exact 41-file confined author kit in
PREREG.md. The paths and hashes below refer to that kit, not a different full
repository edition. Legacy two-lane descriptions in those files do not override
the one-lane build identity in docs/info.md and tools/README.md.

| Author-kit file | Location and fact | SHA-256 of file |
|---|---|---|
| `docs/info.md` | lines 3, 7: 60 MHz clock, core enabled every third edge, memory sizes and configuration SPI; 50 ns is derived from 60 MHz / 3 | `d6ae79f85c3c9c7be135ed3ff7c3c8a7671594032705d8e501d62cec27ad128d` |
| `docs/isa.md` | line 27: CPU pin p is uio[p], p in 0..7 | `2ffbaeea2fd4b4663c72a4f238ae9ab3daaefe63aeded8aa615ff1dfd7ed8c92` |
| `docs/architecture-excerpt.md` | lines 24, 27, 66, 693, 1578–1613: command/memory overhead, CPU pin mapping, six lane slots, hold+1 and fifteen UO/UIO destinations | `71129cadda0fa64d0457614b1bdff4e2dac9e0df646a715a26a7fe418a235b4e` |
| `tools/README.md` | lines 3–5: one-lane configuration and converter/pin timer; older profiles do not certify this build | `14163a14ce8e47f67884bfd81e8da1c3b8c70d418d8c0aec8a785ae5c3974525` |
| `simulator.py` | lines 23, 34–41: returned output/OE and UIO capture segment interface; no UO capture field | `fc498cc2b4f00dd4dcde145f9e9de25e864481f64af5a05b1e6ed00958a8cfa6` |

The author-kit notes identify the timer/converter but do not establish
arbitrary-protocol sub-tick generation. No faster generic capability
is assumed to rescue a rate exclusion. The pre-draw rule is specifically the
50 ns generic-grid screen registered here. It makes no physical impossibility
claim about a separately qualified fast-path implementation.

FEASIBLE means that a sourced operating point fits the declared edge-spacing and
pad budgets at the ideal digital boundary. The table gives an explicit point,
including tick-compatible widths where relevant. It does not mean a program has
been written, that commands can sustain the schedule, that independent outputs
are available, or that every protocol, timing and drive requirement is satisfied.
Those are mandatory per-case checks before credit. Rise/fall slew, voltages,
optical/RF power, analog converters and physical buses are outside this digital
screen. A minimum pulse width is a lower bound on duration, not a demand to run
that fast. Slower operation is used only where the source permits it.

INFEASIBLE requires a cited bound that leaves no point in this screen's profile.
Only those IDs are removed before the draw. UNKNOWN means that a decisive normative
operating bound was not found for the generic ID or its timing window remains
unspecified. UNKNOWN stays eligible. Decoder baud defaults and analyzer sample-rate
floors are not transmitter minimums. A rate problem discovered after drawing stays
in the eight-case denominator as FAIL or UNGRADABLE. There is no redraw.

## Complete result

Line counts below describe the selected digital boundary. The TSV distinguishes
the lines a transmitter drives from the decoder's minimum capture channels.
Signal returns and external circuit components are disclosed separately.

| ID | Result | Sourced point or unresolved bound | Driven/observed lines |
|---|---|---|---|
| ac97 | INFEASIBLE | required BIT_CLK high and low are each 36–45 ns, below a 50 ns generic pulse | 3 observed; normal controller and codec divide ownership |
| dali | FEASIBLE | legacy 1200 bit/s; 416.65 µs half-cells fit cited limits | 1 baseband signal |
| dmx512 | FEASIBLE | 250 kbit/s; 4 µs cells; transmitted BREAK 100 µs, MAB 20 µs | 1 UART-side signal |
| dsi | UNKNOWN | 1200 Bd is sourced; permissible transmitter timing window not found | 1 baseband signal |
| em4305 | FEASIBLE | 125 kHz reference; 32-period symbols; proposed 18/14-period zero envelope | 1 modulation signal |
| graycode | UNKNOWN | code adjacency found; no generic absolute rate bound | 1–8 |
| iec | FEASIBLE | Commodore talker setup 20 µs, external-talker data-valid 60 µs | controller 3, talker 2; 3 observed |
| ir_rc5 | FEASIBLE | manufacturer profile, 889 µs envelope half-bits | 1 |
| ir_rc6 | FEASIBLE | manufacturer's permitted carrier example gives 444 µs half-bits | 1 |
| lpc | FEASIBLE | documented DC–33 MHz clock range; choose 100 kHz | 6 observed; reset may require a seventh |
| mdio | FEASIBLE | aperiodic MDC, period at least 400 ns; choose 100 kHz | station manager 2 |
| microwire | FEASIBLE | M93Cx6 DC–2 MHz; choose 100 kHz | controller 3, device 1; 4 observed |
| miller | UNKNOWN | generic line code; 106000 decoder default is not normative | 1 |
| morse | FEASIBLE | normative ratios allow a selected 1 ms unit | 1 |
| ook | UNKNOWN | generic modulation; no selected normative message/timing profile | 1 |
| parallel | UNKNOWN | generic data bus; width, strobe and timing contract unspecified | 1–8 data, optional clock |
| qi | FEASIBLE | ASK direction at 2 kbit/s; 250 µs half-cells | 1 baseband signal |
| sda2506 | FEASIBLE | choose 10 µs clock phases and at least 5 µs data stability | 3 controller signals |
| sdcard_sd | FEASIBLE | native SD permits a 100 kHz identification clock | command-only 2; data profiles 3–6 |
| seven_segment | UNKNOWN | no generic refresh/transition-rate bound found | 7, optional decimal point 8 |
| spdif | UNKNOWN | 128 UI/frame sourced; normative permission for non-enumerated 39.0625 kHz or Level III varispeed on the 50 ns grid is unverified without the full standard | 1 |
| st7735 | FEASIBLE | four-line serial write clock 100 kHz, slower than specified maximum | 4, plus any declared reset/straps |
| stepper_motor | FEASIBLE | DRV8825 profile: 1 kHz STEP, 500 µs phases | STEP/DIR 2 |
| tdm_audio | FEASIBLE | CS42432 profile: 2 MHz SCLK, 7.8125 kHz frames, 8 × 32-bit slots | 3 observed; count any required MCLK separately |
| tlc5620 | FEASIBLE | serial clock 100 kHz; LOAD pulse 1 µs | 3 changing signals, or 4 with LDAC |
| wiegand | FEASIBLE | NIDAC PSC2 profile: 50 µs pulse and 2 ms separation | 2 |
| z80 | FEASIBLE | slow CMOS Z84C0004 timing permits long pulses | 11 observed decoder channels |

## Rate exclusion and qualifications

**The sole rate exclusion is `ac97`.** Intel's
[AC’97 revision 2.1, Table 56](https://www.alsa-project.org/files/pub/datasheets/intel/ac97r21.pdf#page=103)
uses printed page 103, which is also PDF page 103 (zero-based page index 102),
and requires both clock phases to be no longer than 45 ns. The generic grid's shortest
nonzero pulse is 50 ns. Variable audio sample rates do not lower BIT_CLK. This is
a maximum pulse-width argument; it does not mistake a minimum pulse width for a
minimum rate. The three-channel digital waveform needs a valid clock as well as
SYNC and serial data. A normal controller receives BIT_CLK from its codec; using
such a source would be active clock assistance, not an autonomous slower mode.
Only DUT transmit pads reach this census decoder. No external clock is silently
substituted for the missing DUT clock. This scope qualification is part of the
pre-draw exclusion, not a claim that every conceivable assisted AC’97 experiment
on this design is impossible.

**LPC stays in.** Its common 33 MHz clock is not a normative lower bound. The
[ST M50LPW116 clock table and note](https://www.mouser.com/datasheet/2/389/stmicroelectronics_M50LPW116-1206453.pdf#page=28)
permit clocks down to DC. The chosen clock can therefore be slow. This establishes
rate eligibility only. Turnaround, output-valid timing, payload and any active
target assistance still need a complete per-case contract.

**S/PDIF is classified UNKNOWN and remains eligible.** The
[base interface](https://standards.iteh.ai/catalog/standards/iec/796023fe-d71c-49aa-8f59-1e6eac84a8d0/iec-60958-1-2021)
has 128 unit intervals per sample frame. Rounding conventional 32/44.1/48 kHz
edges to a 50 ns grid introduces quantization error above the cited transmitter
jitter bound, while an exact 200 ns UI (4 ticks) corresponds to a non-enumerated
39.0625 kHz frame rate.
[IEC 60958-3's channel-status table](https://cdn.standards.iteh.ai/samples/11475/4aabd024437b4f73aef533e733067d28/IEC-60958-3-2003.pdf#page=13)
includes a sampling-frequency-not-indicated code. This is a metadata omission,
not a proven normative license for arbitrary sample rates. Only public catalog
and preview excerpts were inspected. Neither non-enumerated-rate compliance nor
Level III variable-pitch compliance is established. If spdif is drawn, the full
IEC 60958-1/-3 clauses and a compliant profile must be verified and sealed before
author release. If no compliant 50 ns point exists under the full standard,
spdif stays in the denominator as UNGRADABLE or FAIL.

**Source limits remain visible.** The SDA2506 mirror displaces a timing-table cell;
the selected 10 µs phase fits either reading, but the original column layout must
be reviewed for a drawn task. The native-SD clock-control quote was checked in the
search index; direct access to that PDF failed. It supports the 100–400 kHz clock
claim, not a complete modern electrical timing table. The RC-5, RC-6, Qi and
Wiegand rows identify manufacturer profiles explicitly. Their wider standards or
analog interfaces are not inferred from these descriptions. The Miller default
quote is secondary decoder source only.

**Line-count traps remain visible.** MICROWIRE's four captured lines belong to two
devices. TLC5620 needs LOAD for a completed command despite the decoder requiring
only clock and data. Native SD's two-channel minimum is for commands, not a
four-bit data transfer. The Z80 row is the decoder's 11-channel projection, not
the complete address/data/control bus. The capture currently exports only eight
UIOs. If z80 is drawn, a separately sealed and controlled UO capture extension is
mandatory; absence gives UNGRADABLE. The 15-pad screen is not reduced to eight
after a difficult draw. Any active peer, acknowledgment, clock or converter
setup beyond the autonomous hand-in is reported as ASSISTED and earns no
autonomous pass.

## Audit of all exclusions

[EXCLUSIONS.tsv](EXCLUSIONS.tsv) contains all 111 inventory IDs, every original
rule flag, existing-program flags, the new rate classification and final eligibility.
The fixed pre-draw filters exclude 51 stacked IDs, `gpib` for 16 required signals,
15 exact trial overlaps, six semantic tasks and 11 existing implementations or
documented demonstrations. That leaves the 27-ID input. The additional AC’97 rate
exclusion leaves 26. There are 85 total exclusions, each with a reason.

The six semantic exclusions are `counter`, `guess_bitrate`, `jitter`, `signature`,
`timing` (host analysis) and `pwm` (the decoder's expressly analog-valued task).
This does not claim an inability to emit PWM. The 11 existing IDs are `can`, `i2c`,
`i2s`, `jtag`, `onewire_link`, `ps2`, `rgb_led_ws281x`, `spi`, `swd`, `uart` and
`usb_signalling`. PS/2 includes its documented implementation even though its PSA
is absent from the export. SD-over-SPI is not treated as native SD; I²S is not
treated as TDM or S/PDIF; 10BASE-T is not treated as MDIO.

[INVENTORY.tsv](INVENTORY.tsv) retains all 111 IDs, stack dependencies, required and
optional channel dictionaries and options/defaults. It omits the
two bulk source-comment columns to avoid publishing personal contact details and
irrelevant code commentary. The exact pinned decoder input archive is
`decoders-0.5.3.tar`, SHA-256
`7e60d5b73d51e0cbe9d7309d42a0ac26b2d599124e8bfbbd427171056bd67068`.
The pinned decoder-listing digest is
`074ed75088614a43a4c9b8fa24768dd040c417ac2bb88b44d2b8a487c70e2ae6`.
Locations beginning `decoders/` refer to members of that archive. Public upstream
source URLs are locators; the archive hash binds the actual version used. No
rate exclusion relies on unverified upstream decoder comments.

## Minimum task size and pin/grid check

The pre-draw bounds in PREREG.md require at least four data lines and eight
transitions for parallel/graycode, and at least two Morse words containing dots,
dashes, letter gaps and a word gap. Four data lines fit within the eight directly
controlled UIO pads; even a separately declared strobe uses only a fifth pad.
Eight transitions impose no extra simultaneous-line requirement. For Morse the
registered 1 ms unit is 20,000 ticks; 3-unit and 7-unit intervals are 60,000 and
140,000 ticks. All are exact multiples of 50 ns on one output pad. Thus these
lower bounds fit the documented output count and generic grid and are retained
without reduction. This checks pins and time quantization, not completed firmware,
capture cost, decoder behavior or all instruction overhead; those remain mandatory
per-case controls. For z80 the organizer must build/control the UO capture extension
within the fixed eight-hour organizer cap, or retain the drawn case as UNGRADABLE.
