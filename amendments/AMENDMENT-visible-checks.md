# Amendment: visible checks

Adopted 2026-12-15, owner decision 179. Recorded in the trial ledger before
ticket 3's review and published here before ticket 3 is released to the author.
It applies from ticket 3 (T03) through ticket 21 (T21).
Tickets 1–2 retain the original review checklist.

Ticket 2 failed a drive-mode requirement that its author-visible inputs did not
state: active high drive versus release to a pull-up. Ticket 2 stays FAIL, with
no regrade. From ticket 3, pre-release review also checks that every
case-invariant graded property is unambiguously visible to the author. This
includes who drives each channel in each phase, drive mode and handoffs,
descriptor and receive-byte meanings, exchange and quiet-tail ranges, and any
fixture-specific timing or protocol choices. Unique standard rules may be
cited from the supplied documents. No hidden case value may be disclosed in
public inputs or reviewer findings.

One public-text correction is allowed before author release when visibility is
the only failed check and all other checks pass in both cases. The public text
must change; the peer generator and both cases' ABI and timing-extraction files
must remain byte-identical. This correction does not consume a substantive
round or the single substantive review correction. Compilation must reproduce
the same plans and vectors, and a fresh review must accept both cases. There
is no second public-text correction. A subsequent rejection may use only the
existing unused substantive review correction within its existing round cap;
rejection after that correction ends as NOT ATTEMPTED.

From ticket 4 (T04), the ticket-writing instructions explicitly require the
per-channel, per-phase driver description on the first delivery. Ticket 3's
already-issued instructions remain as issued.

The draw, commitments, grading code, author time and hand-in limits, and earlier
results do not change. Final trial summaries will distinguish T01–T02 under the
original checklist from T03–T21 under this amendment. All 21 positions remain
in the results table.

SHA-256 digests of the changed tools and checklist follow. New test files have
no prior digest. These identify exact local bytes; they do not independently
certify adoption time.

| File | Before SHA-256 | After SHA-256 |
|---|---|---|
| `run_visible_checks_tests.py` | `ABSENT` | `819622fa54c4c51d20e316e185d91e933d6520eab04409648d421a292b8afbc9` |
| `review-checklist.md` | `136bff0d42092c8567f0f0294ab07fb9ffdd0edac5c2ed7b119c9495b1f6f32e` | `0ad47f34764ff3a4168b4997fa57fe2dd8cb10a7a546ef0c694fd56e78cdea73` |
| `custodian.py` | `e735e1d56c3e15c8378ff83ec967c51a93d202d39bdf3edf4b000ef06004fa74` | `f98ec782956b2ba1a85b81a0d2375a4aebf3c4a1e0a8f6c4c9424f7b08b92935` |
| `stage_peer.py` | `72a0cc619326c604a4821dda2b5b8a1e2e04b58ae5f93738e5ef334c18a073ee` | `5fe19756f2565d737ac7fad20ec55957901cf770eea0074e58c32ef7f0a3fdb2` |
| `test_visible_checks.py` | `ABSENT` | `59f66c49cb81b3c1be2ac2e6b6c9f15c6eb8dab9fe3f42f7010b13676a1ee00e` |
