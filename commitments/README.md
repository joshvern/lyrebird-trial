# Checking the commitments later

`registration.json` contains ordinary SHA-256 digests of the original
registration artifacts and the frozen RTL map. These are commitments to bytes;
the withheld files themselves are not included. `SEALED.sha256` is the original
checksum line for the public eligibility table. The full revision manifest is
withheld, with its own digest published instead.

`ledger.json` exports every existing salted commitment event, including
superseded seals, from a fixed ledger snapshot. It also lists the digest of every
original ledger entry, the journal digest, and the chain tip, for later comparison
with the unedited journal. Exported fields are a subset, not original entry bytes.
All UTC times are recorded claims, not independently certified timestamps.

For each file in a salted commitment, disclosure must supply its original exact
bytes and its original per-file nonce. Recompute:

```text
h = lowercase_hex(SHA256(file_bytes))
commitment = lowercase_hex(SHA256(UTF8(nonce + ":" + label + ":" + name + ":" + h)))
```

The nonce is the original 64-character lowercase hexadecimal string, used as
text, not decoded bytes. `label` and the basename `name` must match the published
event exactly. Use the event's sequence number to distinguish superseded seals.
The nonces remain withheld to protect guessable case data.

At this snapshot only em4100 and am230x have peer commitments. Only em4100 has
the two complete case seals and an author release. Do not infer commitments for
the other 19 tickets. The em4100 case seals precede its release entry in ledger
sequence, but share its UTC second. The hand-in digest and time are included;
they do not establish the time of first firmware writing. Full chronology,
binding of every judged artifact, and author isolation require later audit.
Ticket 1's final outcome is NOT ATTEMPTED because its isolation audit failed.

For later tickets, append commitments before firmware work starts and retain
all previous seals and results. At disclosure, audit the original journal,
files and nonces against this snapshot and check each ticket's chronology.
