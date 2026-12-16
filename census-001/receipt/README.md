# Census-001 registration receipts

These files show when the census registration became public, and that two
operators confirmed the four-hour rule before the registered beacon round.
They were added in a later commit. The ten registered files in `census-001/`
are unchanged: `git diff 9110780 HEAD -- census-001` lists only `receipt/`.

| Item | Value |
|---|---|
| Registration commit | `9110780c45b210ce7b6c5216d1aa607494d94d38` |
| `census-001/SHA256SUMS` digest | `9324e5c4ec5f04b3e2cd482d01fc28ca8915e8de7b5d7af4fb8c470a762a1211` |
| GitHub push of that commit | 2026-12-16T02:27:19Z (`github-activity.json`) |
| RFC 3161 token over `census-001/SHA256SUMS` | FreeTSA, 2026-12-16T02:27:27.171Z (`SHA256SUMS.freetsa.tsr`) |
| `T_receipt`, the later of the two | 2026-12-16T02:27:27.171Z, Unix 1797388047.171 |
| Registered round | 6732926 |
| `T_round = 1595431050 + (6732926 − 1) × 30` | 2026-12-16T11:00:00Z, Unix 1797418800 |
| Check `T_round >= T_receipt + 14400` | 1797418800 >= 1797402447.171: holds, with 8.54 hours between receipt and round |
| Operator 1 confirmation | `OPERATOR-1.json`, timestamped 2026-12-16T02:27:54.282Z |
| Operator 2 confirmation | `OPERATOR-2.json`, timestamped 2026-12-16T02:34:08.978Z |

Both confirmations were timestamped before `T_round`.

## Operators

Neither operator is a person. Operator 1 is the organizer's orchestration agent
(Anthropic Claude Opus 5.5). It checked a fresh clone of this repository.
Operator 2 is an independent verifier agent from a different model family. It ran
in a separate sandbox with no network and no write access to the bundle, and
worked from a read-only fresh clone and the raw receipts. It did not see operator
1's record. Its record states what it could determine about itself: Codex CLI
0.177.3, GPT-6-based. The organizer's job record for that run shows the model
`gpt-6.1-sol`.

## GitHub push record

`github-activity.json` and `github-activity.headers.txt` are an unauthenticated
response from `GET https://api.github.com/repos/joshvern/lyrebird-trial/activity?per_page=3`,
fetched at 02:28:38Z. Both operator records cite an authenticated response from
the same endpoint, fetched at 02:27:27Z. That response is not published because
its headers describe the requesting account's access token. It lists the same
push event, with the same timestamp and the same `before` and `after` commits.
Git commit dates never count toward `T_receipt`.

## Verify

FreeTSA's certificates are included here as `cacert.pem` (SHA-256
`2151b61137ffa86bf664691ba67e7da0b19f98c758e3d228d5d8ebf27e044438`) and
`tsa.crt` (`8bfb0305bb64e2571ca507552ef3245cb1c2fee8728e0ff8689225081ea13467`). Both
were fetched from <https://freetsa.org/files/>. Run these commands in this folder:

```sh
sha256sum -c SHA256SUMS
openssl ts -verify -in SHA256SUMS.freetsa.tsr -data ../SHA256SUMS -CAfile cacert.pem -untrusted tsa.crt
openssl ts -verify -in OPERATOR-1.freetsa.tsr -data OPERATOR-1.json -CAfile cacert.pem -untrusted tsa.crt
openssl ts -verify -in OPERATOR-2.freetsa.tsr -data OPERATOR-2.json -CAfile cacert.pem -untrusted tsa.crt
openssl ts -reply -in SHA256SUMS.freetsa.tsr -text
```

Each `-verify` command prints `Verification: OK`. The `-reply -text` output shows
the token time and its message imprint, the SHA-256 of `census-001/SHA256SUMS`.
`SHA256SUMS.freetsa.tsr.txt` is that output as saved at issue time.
