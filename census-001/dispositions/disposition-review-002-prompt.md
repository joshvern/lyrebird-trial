# Cross-family review 002: census-001 amended dispositions for iec and lpc

You are an independent reviewer from a different model family than the organizer who wrote these dispositions. Work read-only in the current directory (kit/). Do not use the web. Read every file you cite. A first review (review-001/, a Gemini conversation you have no memory of) rejected two dispositions; the organizer answered by appending amendments to DISPOSITIONS.md. Earlier entries stay unedited (append-only).

Registered rules: PREREG.md, RATES.md, RATES.tsv. Decide, citing file:line:

1. iec amendment (section "Cross-family review 001 and amendments", subsection iec): overall UNGRADABLE, hand-in NOT ATTEMPTED, assistance ASSISTED as separate fields; the rule restated as PREREG 533-536 for every ID; non-release because the five phase-specific cross-wire limits cannot be isolated by a generic check kind and there is no external listener. Does this answer every iec required change from review-001? Is the "phase-specific" argument correct against prep/iec/PREP-REPORT.md and the judge-005 kinds (census-judge-005-r2-delta.md)? Is it consistent with how lpc and ir_rc5 were treated?
2. lpc amendment (release gates (a)-(d), fail-closed) and the later lpc entry ("gate (c)/(d) failed: UNGRADABLE"). Check the decoder argument yourself in prep/lpc/decoder-lpc-pd.py.copy (decode(), around lines 317-370) and prep/lpc/explore/ (black-box runs with request/stdout files): is it true that every waveform meeting t150 (LAD changes 2-11 ns after the LCLK rising edge) with LCLK high >= 11 ns is decoded with doubled nibbles, so that no known-good control can pass both t150 and an exact payload check? Is there any waveform shape, faithful to LPC and to the cited limits, that the unmodified decoder decodes exactly? Is UNGRADABLE the registered outcome (PREREG 498-500, 518-522, 531-536, 557-565)? Is attributing it to the harness (not the chip) correct, and is the FAIL-by-construction prediction kept honestly?
3. Selection effects after both amendments: is the sensitivity-reporting commitment adequate? Is there any remaining inconsistency between IDs (spdif, iec, lpc, ir_rc5)?

Output one raw JSON object, nothing else:
{"reviewer_family": "...", "reviewer_model": "...", "outcome": "ACCEPT" | "REJECT",
 "per_id": {"iec": {"verdict": "AGREE" | "DISAGREE", "reasons": ["... file:line ..."], "required_changes": []},
            "lpc": {...}},
 "other_findings": ["..."]}
ACCEPT only if both are AGREE with no required change.
