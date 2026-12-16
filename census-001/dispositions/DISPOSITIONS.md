# Census-001 organizer dispositions (append-only)

Each entry: ID, preparer outcome, the rule applied, the disposition, and what still has to happen before the row is recorded. Every UNGRADABLE disposition gets a cross-family review before any row is recorded.

## spdif (position 7), 2026-12-16T11:27:48Z

Preparer: BLOCKED. Rule: RATES.md lines 135-138, registered before the draw: "If spdif is drawn, the full IEC 60958-1/-3 clauses and a compliant profile must be verified and sealed before author release. If no compliant 50 ns point exists under the full standard, spdif stays in the denominator as UNGRADABLE or FAIL." The full IEC 60958-1/-3 text is sold. Only the catalog page and a 15-page preview of part 3 are free (preparer sources raw/1, raw/2). Disposition: UNGRADABLE unless the owner buys the standard; no purchase without the owner. No substitute source is used, because the registration names these standards.

## lpc (position 3), 2026-12-16T11:27:48Z

Preparer: BLOCKED (second stop, after the orchestrator supplied the registered ST M50LPW116 datasheet from the DigiKey mirror, and ruled that every host limit is checked even if unmeetable). Sources: ST M50LPW116 Tables 22-23; Intel ICH7 datasheet Table 23-19 (host LPC timing: t150 LAD valid delay 2-11 ns, t157 LFRAME# valid delay 2-12 ns, t151 LAD output enable delay min 2 ns, t152 LAD float delay max 28 ns); Intel LPC 1.1 (AC limits deferred to the sold PCI 2.3).
- t151 and t152 apply to one OE direction each. No judge-004 check kind can express a bound on only the rising or only the falling OE edge without adding limits the sources do not state. They are mandatory and unimplemented. PREREG lines 533-536: "Unsupported profiles must be implemented, sealed and controlled before release, or the drawn case is UNGRADABLE."
- Even with them implemented, t150 and t157 cannot be met on the output grid. A LAD or LFRAME# change is either simultaneous with the LCLK rising edge (0 ns, below the 2 ns minimum) or at least one 16.67 ns chip-clock update later (above 11 or 12 ns). A graded attempt would FAIL by construction. The target role does not help: a target must drive LAD within 11 ns of the host's LCLK rising edge, and input sampling alone takes up to 16.67 ns.
- Disposition: UNGRADABLE (unimplemented mandatory checks), and the FAIL-by-construction arithmetic is reported alongside. No judge extension after the draw, because it could not change the non-pass outcome.

## iec (position 4), 2026-12-16T11:28:33Z

Preparer: AWAITING JUDGE (packet aa5010f0…, PACKET OK, 8/8 controls as expected, unsealed). Two issues, each sufficient:
1. Assistance. The registered RATES.tsv caveat for iec says: "A complete acknowledged transaction needs a listener. Any active listener/acknowledgment is ASSISTED and cannot earn autonomous credit. These timing bounds do not waive that requirement." The pinned decoder emits nothing without the listener's DATA pulls, so the preparer had the DUT script both the talker and the listener and classified the case autonomous. That contradicts the registered caveat: the acknowledgment is a listener behaviour, whichever party generates it. PREREG lines 545-552: such a case is declared and reported ASSISTED and does not count as an autonomous pass.
2. Unimplemented mandatory checks. Five cited cross-wire limits (T_NE <= 200 us, T_F <= 1000 us, T_RY <= 60 us, T_BB >= 100 us, T_YE >= 200 us; C64 Programmer's Reference Guide p.365) need an edge-to-edge interval between two wires. judge-004 has no such kind. PREREG: "an unrun mandatory check prevents PASS"; lines 533-536 make an unsupported profile UNGRADABLE.
Disposition: classified ASSISTED by registration, with no autonomous credit possible. Not released, and no judge extension after the draw: the extension could only make an ASSISTED result gradable, never an autonomous pass. Recorded as UNGRADABLE (autonomous), with both reasons and the retained unsealed packet hash.

## lpc (position 3), amendment, 2026-12-16T11:31:00Z

The UNGRADABLE disposition above is withdrawn. PREREG lines 533-536 ("Unsupported profiles must be implemented, sealed and controlled before release, or the drawn case is UNGRADABLE") anticipates implementing check support after the draw and before release, as a dated deviation (lines 499-501). Recording UNGRADABLE would attribute a predicted chip limitation (t150 and t157 unmeetable on the output grid) to the harness. New disposition: PENDING judge-005 (edge_delay kind, covering the OE-direction limits t151 and t152). If judge-005 is installed and the packet is completed and reviewed, lpc is released, and the observed result stands; the FAIL-by-construction prediction is recorded before release. ir_rc5's ungraded message time takes the same path. iec keeps its ASSISTED classification (registered caveat), so judge-005 cannot produce an autonomous pass for it.

## Cross-family review 001 and amendments, 2026-12-16T11:50:35Z

Review: operations/disposition-review-001 (prompt and kit there; Gemini 4 Neon, read-only, job 20261216T114300-disposition-review-001, 308 s, raw output in jobs/). Outcome REJECT: spdif AGREE, iec DISAGREE, lpc DISAGREE. Each finding is answered below; nothing above is edited.

### spdif

AGREE, no change to the disposition. Correction: the part-3 file (prep/spdif/sources/raw/2/p3.pdf) is a 14-page preview ending at printed page 12 and stamped withdrawn; "15-page" above and in the preparer report is wrong.

### iec, amendment

- The label "UNGRADABLE (autonomous)" is withdrawn. PREREG lines 557-565 report the overall outcome, the hand-in status and the assistance as separate fields. iec: overall UNGRADABLE; hand-in NOT ATTEMPTED; assistance ASSISTED (registered RATES.tsv caveat, row iec).
- The rationale "no judge extension after the draw" is withdrawn; the lpc amendment contradicts it. The rule applied to every drawn ID is PREREG lines 533-536 as written: a drawn case is released when every mandatory check can be implemented as a generic check kind, sealed and controlled before release; otherwise it is UNGRADABLE (lines 498-500).
- iec does not meet that rule. Its five cross-wire limits are phase-specific: T_NE (<= 200 us) and T_RY (<= 60 us) bound the same DATA-rise to CLK-fall edge pair in different handshake phases, and T_YE overlaps the bit cells. A generic edge-pair check over a message window cannot tell those phases apart. Isolating them needs a protocol-state-aware judge or per-byte absolute windows that impose a schedule the sources do not state; neither is adopted. The registered harness also has no external listener for the acknowledgement. iec therefore stays UNGRADABLE and is removed from the judge-005 scope (brief revision r2). Packet aa5010f0… stays retained, unsealed and unreleased.

### lpc, amendment: release gates, fail closed

lpc is released only after all of these hold; if any fails, lpc is recorded UNGRADABLE with hand-in NOT ATTEMPTED and the failed gate as the reason:
(a) judge-005 is revised (r2: edge_delay is measured backward, from each to-wire edge to the latest from-wire edge at or before it, so that clock edges without an output change are not references; iec removed from scope; the exact-count field renamed), built, cross-family reviewed and installed, and DEVIATION-003.md is final with before/after hashes, the affected cases (ir_rc5, lpc), the equivalence result and the live regression;
(b) DEVIATION-003.md, this file and the lpc FAIL-by-construction prediction are RFC 3161 timestamped and pushed to the public repository before the lpc author release;
(c) the lpc packet is complete, every check including the new ones has passing positive and negative controls, and packet, profile, adapter and source hashes are sealed;
(d) the cross-family sheet review explicitly covers: the faithfulness of the host-only, no-SYNC, abort-terminated profile and its exact payload decoding; the disclosure that the host output limits come from a manufacturer host profile (Intel ICH7 Table 23-19), because Intel LPC 1.1 section 10.1 defers the AC limits to the sold PCI 2.3; and the mirror substitution below.

Mirror substitution: the registered Mouser URL refused automated fetches (prep/lpc/PREP-LOG.md line 4: HTTP/2 INTERNAL_ERROR, then a 13,893-byte bot-block page). The DigiKey copy (sha256 a0b6200b1336ffe35ff125879c44ede7bf766e0d4e2cb68a1ad9b95666ef02b0, 612,229 bytes, 43 pages, dated April 2005) contains the registered quote verbatim at Table 22 note 1 ("Devices on the PCI Bus must work with any clock frequency between DC and 33MHz.", prep/lpc/sources/raw/4/m50.txt line 1687). Content agreement on the registered quote is established; byte identity with the Mouser file is not.

Corrections: (1) prep/lpc/PREP-REPORT.md line 12 says t152 (maximum 28 ns) cannot be met on the 16.67 ns grid. That is wrong: one 16.67 ns update meets it. The unmeetable limits are t150 (2 to 11 ns) and t157 (2 to 12 ns), and t151 (minimum 2 ns) fails only if the enable changes at the same instant as the LCLK edge. (2) The target-role sentence in the lpc entry above quotes no target value. ST M50LPW116 Table 23 gives tCHQV 2 to 11 ns for the device's LAD outputs (PREP-LOG.md line 10). A target role would also take LCLK and frames from outside the hand-in, which is ASSISTED (PREREG lines 548-550). (3) The deviation rule is PREREG lines 500-502, not 499-501.

### Selection-effect disclosure

The lpc decision was made after the draw and after the preparer reports. The census report will therefore give the FAIL and UNGRADABLE counts as observed, and also as they would have been had lpc stayed UNGRADABLE under its first disposition. This makes the effect on the ">= 3 UNGRADABLE" trigger (PREREG lines 642-644) and on the forecast scoring visible. spdif's requirement for the full IEC text was registered before the draw (RATES.md lines 135-138) and is applied as written. The judge revisions (DEVIATION-001 to DEVIATION-003) are published together, each with its hash chain.

## lpc (position 3), gate (c)/(d) failed: UNGRADABLE, 2026-12-16T12:02:38Z

The preparer stopped before building the packet (operations/prep/lpc/PREP-REPORT.md; black-box runs in operations/prep/lpc/explore/): on waveforms with one LAD nibble per LCLK period and LAD changing a few ns after the LCLK rising edge, the registered lpc decoder prints every nibble twice (memory address 0x12345678 decodes as "Address: 0x11223344") and never reaches the data byte.

Cause, from the pinned decoder source (drafts/sigrok-census-prep-001/work/decoders/lpc/pd.py, sha256 2efa66de8a491c2ae6ee424a048e170c46328bc44897d2973d1b01b3c15736f1; copy in operations/prep/lpc/decoder-lpc-pd.py.copy), lines 333-337: the decoder processes a sample when "self.oldlclk == 0 and lclk == 1", but updates self.oldlclk only in the branch that skips the sample. After a rising edge, oldlclk stays 0, so any later pin change while LCLK is still high is processed as another rising edge.

Consequence: ICH7 t150 requires LAD to change 2 to 11 ns after the LCLK rising edge, and ST M50LPW116 Table 22 requires LCLK high for at least 11 ns. Every waveform that meets t150 therefore changes LAD while LCLK is high, and the unmodified decoder reads it twice. No waveform can pass both the t150 check and the exact payload check. PREREG lines 518-522 forbid a lossy adapter that would accept a wrong data byte, and lines 531-536 require a known-good control that passes every check before release. So the profile cannot be controlled, gates (c) and (d) fail, and under the fail-closed rule of the amendment above, lpc is recorded UNGRADABLE with hand-in NOT ATTEMPTED. The reason is a defect in the registered decoder, not a chip result.

The FAIL-by-construction prediction stays on record (PREP-REPORT.md item 3: the chip changes LAD at 0 ns or at least 16.67 ns after its own LCLK edge, so t150 and t157 cannot pass). For the record only, because no run will be made: a chip waveform whose LAD changes at the same instant as LCLK rises would be decoded once per edge by this decoder, and would fail t150.

judge-005 keeps both kinds as built; DEVIATION-003 records that lpc was found UNGRADABLE after the kinds were built, so the only released case using judge-005 is ir_rc5. This disposition goes to cross-family review before the row.

Image check (2026-12-16T12:02:56Z, orchestrator): /usr/share/libsigrokdecode/decoders/lpc/pd.py inside the registered judge image sha256:b085cc1016ab02fc1f0555d6f041d57b99074ec66d4e9c0fe38bd26848594d29 (docker run --rm --network none) has sha256 2efa66de8a491c2ae6ee424a048e170c46328bc44897d2973d1b01b3c15736f1, identical to the copy read above.

## Cross-family review 002 and clarifications, 2026-12-16T12:21:20Z

Review: operations/disposition-review-002 (Gemini 4 Neon, fresh conversation, read-only, job 20261216T120532-disposition-review-002). Outcome REJECT: iec AGREE; lpc DISAGREE on wording and reporting only. The reviewer independently confirmed the decoder defect (prep/lpc/decoder-lpc-pd.py.copy lines 320-337; explore/05 output) and agreed that UNGRADABLE, the harness attribution and the retained prediction are right. Its required changes are applied here.

### lpc: tightened impossibility argument and assistance field

- At the registered operating point (RATES.tsv row lpc: LCLK 100 kHz, 5000 ns high and low; PREREG lines 410-411), every t150 change (2 to 11 ns after the rising edge) falls strictly inside the high phase, so every nibble change is sampled twice. The earlier sentence ("LCLK high for at least 11 ns") left the boundary case d = t_HIGH = 11 ns open; at the registered operating point that case does not arise.
- Independently of timing, the decoder cannot decode a faithful LPC write exactly. Its state machine always uses read-cycle field order, ADDR then TAR then SYNC then DATA (decoder lines 228-293); a memory write sends DATA before TAR and SYNC. Its START handler (lines 161-183, called from lines 349-357) also consumes the cycle-type clock (the first clock with LFRAME# high) as another START, so every later field is shifted by one clock (explore/d5100, explore/d9900). I read both points in the source myself.
- So no faithful autonomous LPC waveform, at any timing, decodes to an exact payload with the unmodified decoder. The case is uncontrollable, as stated above.
- Correction to the earlier "for the record" sentence: a chip waveform whose LAD changes with the LCLK edge avoids the doubling, but would still not decode exactly, because of the field order and START handling.
- lpc fields: overall UNGRADABLE; hand-in NOT ATTEMPTED; assistance none (the profile was autonomous, host only).

### Selection-effect disclosure (supersedes the paragraph in the review-001 section)

The earlier commitment became vacuous once lpc returned to UNGRADABLE. The census report will give:
(a) the observed counts, with spdif, iec and lpc UNGRADABLE, which meets the PREREG lines 642-644 trigger (three or more UNGRADABLE);
(b) the lpc counterfactual: lpc counted as FAIL by construction, which gives 2 UNGRADABLE (below the trigger) and one more FAIL against the forecast in PREREG lines 615-616;
(c) the iec counterfactual: iec released as ASSISTED; autonomous passed/8 is unchanged in every case (RATES.tsv row iec; PREREG lines 550-551);
(d) sensitivity to the post-draw judge revisions: ir_rc5 with and without judge-005. Without it, the message-time check is unimplemented, so a run that otherwise passes would be UNGRADABLE (PREREG line 561), and a failing run stays FAIL.

### Citation correction

The iec amendment says the rule is "PREREG lines 533-536 as written: ... implemented as a generic check kind". Lines 533-536 do not contain the word "generic"; "Generic prepared checks" is at PREREG line 541. Our requirement that post-draw check kinds be generic is our own condition, added under lines 498-500 and 535-536; it is not a quotation.

### DEVIATION-003

The judge-005 delivery's DEVIATION-003.md lists ir_rc5 and lpc as affected. Before it is installed, completed and published, it receives a dated addendum: lpc became UNGRADABLE after the kinds were built, so ir_rc5 is the only case released on judge-005.
