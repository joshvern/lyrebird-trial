# Amendment: author confinement

Adopted 2026-12-14, owner decision 168. Public note prepared 2026-12-15.
Applies from ticket 2 (T02) through ticket 21 (T21).

Before ticket 2, the author-isolation check changed from scanning launch logs
for forbidden reads to running the blind author inside a sandbox with an
audited launch record. The sandbox limits the files visible to the author.
The audit checks the recorded launch against the approved sandbox and the
single recorded attempt. The other source and blindness checks remain.

Ticket 1 stays NOT ATTEMPTED because its original isolation audit failed.
That failure was a defect in our own log scan, not evidence that the author
broke isolation: the scan matched ordinary text anywhere in the author's log,
such as printed paths and references in documents. The other four audit
checks (controls, isolation, blindness and source) passed. The draw, commitments, grading code and earlier results do not change. No
earlier result is regraded or removed, and all 21 positions remain in the
results table.

SHA-256 digests below identify the tool and instruction changes at adoption,
including the hardened launcher. Later tool changes are listed in their own
amendment. ABSENT means the file was newly added.

| File | Before SHA-256 | After SHA-256 |
|---|---|---|
| Custody tool (`custodian.py`) | `45db4d4439347d3069bb88afd8b39c2464a219458b8e905886f65b25ed311b34` | `e735e1d56c3e15c8378ff83ec967c51a93d202d39bdf3edf4b000ef06004fa74` |
| Author sandbox launcher | `a575b56d36d7403c3418d61ad9ffe904ae4b01fc286cbd0fca4d33f8458bd433` | `0ab93513e26dba5187a8d1e3f2febd6058c9b4f75490ea12d685ed782778746d` |
| Instruction renderer (`render_prompts.py`) | `81808a6573e037b881a49bab411866d243bead903c143850208c5abe1fe8ce43` | `79f057f2a8676052d3813ee98ef683636fc961e6e2454fb7d85f0639645e3a4c` |
| Confinement tests (`test_confine.py`) | ABSENT | `fa6e84476dce5a8b68938365fa9b64685d25362f677754d89149ba520277fbf1` |
| Launch instructions | `83214886413286b676dd7fa30e1468e428046c131e197cda64eb0a028232b3c2` | `155b41202671d1551a3117fbbd2cef03b01c456d3c2cbc65228669a951384168` |
| Ticket 2 author instructions | `3dfbe8ea57f38060f46ff42d6850b05c156567d59d448fa2fb093778f5a3f7e9` | `396a3b11df10b8cf28300ebec39e4db6e165d2ad7889984d9a060506d40f9dea` |
| Launcher checksum record | ABSENT | `d45c8ebe451c002114dd6d702709519283c0c65f644531b4be3db1ea2685239f` |
