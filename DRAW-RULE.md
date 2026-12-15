# Draw rule

The inputs are the exact bytes of `draw/ELIGIBILITY.json` and the 64 bytes
decoded from `pulse.outputValue` in `draw/beacon.json`. Preserve the table's
formatting and final LF: its length is 134700 and its SHA-256 is
`7050df7f5b366541d81a15708d8eefd1ac88ed4c576eed934949ade016923eff`.

1. Select rows whose `classification` is `ELIGIBLE`; sort their `id` strings by
   ascending UTF-8 bytes. There must be exactly 21 distinct IDs.
2. For each ID's zero-based index `i` in that sorted list, calculate SHA-256 of
   the following concatenation, without extra separators or whitespace:

   ```text
   ASCII("PinScript-outside-002") || 00 ||
   uint64_big_endian(table_byte_length) || table_bytes ||
   decoded_outputValue || uint64_big_endian(i)
   ```

3. Sort by the resulting 32 digest bytes, with ID bytes as the tiebreaker.
   Positions 1 through 20 are round 1; position 21 is round 2. No redraw or
   replacement is permitted. The draw orders the whole eligible population.

`draw/DRAW.json` retains the original `id`, `i`, and `key` values, along with
receipt fields safe to disclose. Private location fields are omitted. Its
original unedited source is separately committed by hash in
`commitments/registration.json`. The new reproduction script implements the
original formula; it is not the original registration script.

The eligibility table contains the fixed scope cards and screening inventory,
not the subsequently selected hidden cases, seeds, peer programs, or grading
plans. Its opaque provenance hashes do not disclose the documents they hash.
The saved pulse is copied byte for byte. Independent authentication of the
beacon and the registration time requires the corresponding audit evidence;
the reproduction script does not perform those checks.
