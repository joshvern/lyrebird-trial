# Cross-family review: census-001 UNGRADABLE and ASSISTED dispositions

You are an independent reviewer from a different model family than the organizer who wrote these dispositions. Work read-only in the current directory (`kit/`). Do not use the web. Read every file you cite.

Context: census-001 is a pre-registered experiment. Eight protocol IDs were drawn; each becomes one autonomous authoring case judged by a sealed, pads-only judge. The registered rules are `PREREG.md`, `RATES.md` and `RATES.tsv` (registered and published before the draw; they cannot change). The organizer's dispositions are in `DISPOSITIONS.md` (append-only; the lpc entry was later amended). Preparer reports are in `prep/ID/`. The planned post-draw judge extension (a dated deviation) is described in `census-judge-005.md`.

Decide, for each of the three IDs, whether the organizer's current disposition follows the registered rules, citing file:line for every claim:

1. spdif: UNGRADABLE because RATES.md requires the full IEC 60958-1/-3 text, which is sold; the free catalog page and 15-page preview (prep/spdif/sources) are not enough. Check: does the registration really require the full standard, could the free preview alone support a compliant profile without inventing a tolerance, and is UNGRADABLE (not FAIL, not replacement) the right registered outcome?
2. iec: classified ASSISTED by the registered RATES.tsv caveat (the acknowledgment is listener behaviour, whichever party generates it) and recorded UNGRADABLE (autonomous), not released. Check: is ASSISTED the right reading of the caveat; does PREREG require or allow an ASSISTED case to be released and reported separately rather than not released; would releasing it as ASSISTED (with judge-005 edge_delay checks for the five cross-wire limits) be more faithful to the registration, or is non-release acceptable; is "UNGRADABLE (autonomous)" a label PREREG supports?
3. lpc: PENDING judge-005 (amendment), with the FAIL-by-construction prediction recorded before release. Check: does PREREG allow implementing check support after the draw and before release as a dated deviation; is withdrawing the first UNGRADABLE ruling consistent with the append-only rules; is anything missing (for example the deviation's publication before release)?

Also report anything else in these dispositions that a skeptical quantitative reviewer would flag (selection effects, post-hoc choices, wording that overstates).

Output: one raw JSON object, nothing else:
{"reviewer_family": "...", "reviewer_model": "...", "outcome": "ACCEPT" | "REJECT",
 "per_id": {"spdif": {"verdict": "AGREE" | "DISAGREE", "reasons": ["... file:line ..."], "required_changes": ["..."]},
            "iec": {...}, "lpc": {...}},
 "other_findings": ["..."]}
ACCEPT only if all three are AGREE with no required change.
