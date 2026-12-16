# Sigrok census — pre-registration

**Registration. No draw has been made and no author has started.**
Earlier unpublished drafts were reviewed and revised before this first
publication; only this version is registered. This is a separate round of
eight decoder IDs. It tests transmit-direction firmware on the frozen public
one-lane RTL build with ideal digital pads. It claims no hardware behavior,
analog-interface qualification, ASIC timing closure or production adoption.
Its denominator will never be combined with the separate 21-ticket trial.

The predictions were filled on 2026-12-16 UTC, before choosing the beacon round;
the round below was set immediately before publication.
The qualified offline verifier, interpreter and installed py_ecc tree are bound
below. The future round's exact raw response must pass that verifier. No draw is
permitted while the round remains unassigned. All receipt, independent-operator
and before-author-release gates remain mandatory.

## Fixed population

The unit is a decoder ID, not a claim that every ID is a distinct protocol.
The pinned libsigrokdecode 0.5.3 inventory has 111 unique metadata IDs, all present
in the pinned sigrok-cli listing. Raw logic means that the decoder's input type
is exactly `['logic']`. Stacked decoders are excluded even when a lower decoder
is available.

The exact inputs are:

| Input | SHA-256 |
|---|---|
| `decoders-0.5.3.tar` | `7e60d5b73d51e0cbe9d7309d42a0ac26b2d599124e8bfbbd427171056bd67068` |
| `sigrok-cli-L.txt` | `074ed75088614a43a4c9b8fa24768dd040c417ac2bb88b44d2b8a487c70e2ae6` |
| Corrected 27-ID candidate pool | `3ac9f3f6df48b8405b47f6bebc274e7346f3c2ec382b0b4a42a5c0a26f3294f3` |
| **`POOL-FINAL.tsv`, 26 IDs, sole draw pool** | **`0c97429c0bfc8a37ef47e5d6f13a12b3c95b97a273ee7cd487f4e7a5d746d038`** |

The final IDs, in bytewise ASCII order, are:

```text
dali dmx512 dsi em4305 graycode iec ir_rc5 ir_rc6 lpc mdio microwire miller
morse ook parallel qi sda2506 sdcard_sd seven_segment spdif st7735
stepper_motor tdm_audio tlc5620 wiegand z80
```

The input's 84 prior exclusions comprise 51 stacked IDs, one ID needing more
than 15 transmit pads (`gpib`, 16), 15 exact trial overlaps, six fixed semantic
exclusions and 11 existing implementations or documented demonstrations.
[EXCLUSIONS.tsv](EXCLUSIONS.tsv) lists every inventory ID, all rule flags and
the reason for every exclusion. [INVENTORY.tsv](INVENTORY.tsv) retains the channel,
option and stack metadata. Its two bulk code-comment columns are omitted for
publication; the input archive remains bound by hash.

The exact trial-overlap set is `am230x`, `aud`, `avr_pdi`, `cec`, `dcf77`,
`em4100`, `flexray`, `ieee488`, `ir_nec`, `maple_bus`, `mcs48`, `rc_encode`,
`swim`, `t55xx`, `usb_power_delivery`. Six trial IDs are absent from this pinned
release: `cjtag`, `ir_sirc`, `pjdl`, `sae_j1850_vpw`, `sle44xx`, `xy2-100`.
No alias is silently substituted. The semantic exclusions are host-analysis
utilities `counter`, `guess_bitrate`, `jitter`, `signature`, `timing`, and the
explicitly analog-valued `pwm` task. Excluding that task makes no claim about
the ability to generate a digital PWM waveform. The existing-program set is
`can`, `i2c`, `i2s`, `jtag`, `onewire_link`, `ps2`, `rgb_led_ws281x`, `spi`,
`swd`, `uart`, `usb_signalling`. The owner-selected round uses only the novel
pool. No alternative pool is available to the draw.

## Rate rule and accepted risks

[RATES.md](RATES.md) explains the capability comparison and each qualification.
[RATES.tsv](RATES.tsv) records all 27 input IDs, exact quotations, source URLs,
editions, locations, drive-line counts and explicit operating points. Primary
specifications and manufacturer sources take precedence. Decoder comments are
secondary. Neither default baud nor analyzer sample-rate floors establish a
minimum transmitter rate.

The declared generic pin grid is 50 ns and the physical transmit-pad budget is
15. The fast timer/converter is not assumed to supply arbitrary sub-tick protocol
generation. A sourced INFEASIBLE ID is excluded before drawing only when no
compliant point exists in that declared rate/line screen. `ac97` is the sole new
exclusion: required BIT_CLK high and low phases are 36–45 ns, each shorter than
one generic tick. Its fixed bit clock does not slow with audio sample rate.
The scope is the DUT-generated digital waveform seen by this decoder, not a
universal impossibility claim about separately qualified assisted fast-path work.
No other rate or line exclusion is added.

FEASIBLE is a sourced rate/line operating point, not demonstrated firmware fit or
protocol conformance. Every applicable timing and drive limit still has to pass.
UNKNOWN IDs remain eligible: `dsi`, `graycode`, `miller`, `ook`, `parallel`,
`seven_segment`, `spdif`. The registration explicitly accepts their unresolved normative
rate bounds. If any drawn case later proves impossible or lacks a valid timing
profile, it remains in the denominator as FAIL or UNGRADABLE. No replacement,
redraw or post-draw eligibility change is permitted.

The registration also explicitly accepts the `z80` capture risk. Its minimum
decoder projection needs 11 channels. The current public capture exports eight
UIO levels and OE, not dedicated UO levels. A separately sealed UO capture
extension and its controls are required before that case can receive credit.
If z80 is drawn, the organizer must build the extension and its controls within
a fixed eight-hour organizer cap. The clock starts at the first extension work,
includes implementation and controls, and cannot restart. If controls do not pass within that cap, z80
stays drawn and is UNGRADABLE.
Fifteen pads do not imply fifteen independent signals. Addresses and the rest of
a complete Z80 bus are outside that decoder projection; no full CPU-emulation
claim follows. Wider profiles, extra controls and constant signals must be counted
on their task sheet. These risks are accepted before the draw, not waived later.

## Beacon, public receipt and exact shuffle

The beacon is the **League of Entropy drand mainnet, 30-second chained network**.
The organizer checked these identical chain-info records from
[`api.drand.sh`](https://api.drand.sh/info) and
[`drand.cloudflare.com`](https://drand.cloudflare.com/info) at
**2026-12-16 00:22 UTC**:

| Parameter | Pinned value |
|---|---|
| Chain hash | `8990e7a9aaed2ffed73dbd7092123d6f289930540d7651336225dc172e51b2ce` |
| Public key | `868f005eb8e6e4ca0a47c8a77ceaa5309a47978a7c71bc5cce96366b5d7a569937c529eeda66c7293784a9402801af31` |
| Scheme | `pedersen-bls-chained` |
| Period | 30 seconds |
| Genesis | 1595431050 Unix seconds |
| Group hash | `176f93498eac9ca337150b46d21dd58673ea4e3581185f869672e59fa4cb390a` |
| Beacon ID | `default` |
| Round | `6732926` (scheduled 2026-12-16 11:00:00 UTC, Unix 1797418800) |
| Scheduled time | `time = 1595431050 + (round − 1) × 30` Unix seconds |

The saved dual-endpoint record has SHA-256
`8d2245358988c3583cddc0d35de92880fa4cf3642717ccd6aa3dd262ac14fc90`. Its chain-info records agree. They authenticate no
future round's BLS signature on their own. They are not a seed or a draw.

Just before publication the organizer sets one integer `round` in PREREG.md and
draw.py, regenerates SHA256SUMS, and commits all ten files in one commit to
`census-001/` of the public `joshvern/lyrebird-trial` repository and pushes it:
PREREG.md, POOL-FINAL.tsv, INVENTORY.tsv, EXCLUSIONS.tsv, RATES.md, RATES.tsv,
TASK-SHEET-TEMPLATE.md, draw.py, drand_verify.py and SHA256SUMS. Never inspect
that round's randomness first. Retain the branch and immutable commit SHA.

Right after the push, obtain an RFC 3161 timestamp token over the exact
SHA256SUMS bytes from at least one public timestamp authority (FreeTSA). Archive
GitHub's server-recorded push event for that commit: the repository activity API
response, including its HTTP Date header. Publish these receipts later under
`census-001/receipt/`. The ten registered files are never changed.

Define `T_receipt` as the later of GitHub's recorded push time and the earliest
valid timestamp-token time. Git commit dates never count. All times use Unix
seconds and UTC. The required inequality is
`T_round = 1595431050 + (round − 1) × 30 >= T_receipt + 14400`.

Before T_round, each of two operators checks the published bytes against
SHA256SUMS, the token signature and message imprint, the push time and the
inequality. Each writes a confirmation record containing operator identity,
model and version, commit SHA, SHA256SUMS digest, T_receipt, round, T_round and
confirmation UTC. Each record is itself RFC 3161-timestamped and published under
`census-001/receipt/` before T_round.

Operator 1 is the organizer's orchestration agent, an Anthropic Claude model.
Operator 2 is an independent verifier agent from a different model family, an
OpenAI Codex model, in a separate sandbox with no write access to the bundle.
It works from the archived receipt files and a fresh clone of the public repository. Neither operator
is human. The records disclose each model and version.

A late, missing, unanchored or conflicting registration invalidates the round.
No substitute round, adjacent response or retroactive receipt qualifies it.
A new registration must be explicit and precede any inspection of its randomness.

After the registered round, authenticate the exact response using the pinned
chain, public key and scheme. Verify the BLS signature and chained-message
construction/linkage, including the previous signature as required by that scheme.
Also verify `randomness = SHA256(signature)`. Archive the complete unmodified
response, chain records, verification command, tool version/hash, exit code and
verification evidence. An absent or unverifiable response leaves the draw pending.
No unverified beacon is a valid draw. Two operators independently verify the
beacon and reproduce the permutation.

**Pinned offline verification — 2026-12-16 UTC.** The separate trial uses NIST;
its [public draw script](https://github.com/joshvern/lyrebird-trial/blob/master/scripts/reproduce_draw.py)
contains no drand BLS verifier. This census uses the separately qualified
`drand_verify.py`, version
`census-drand-verify-1.0.0`. Its SHA-256 is
**`b7e1e4fe6f78da653391730c1097cec9d071a37706fa2c1ccb8f5f76ff089765`**.
It is one of the ten registered files, beside draw.py.

The verifier requires CPython 3.12.13 and py-ecc 8.0.0. The qualified interpreter
executable SHA-256 is
`9ed008e5a8685235361f0c53771b520ab082dd99a877ad2fd796a93fa4c0b488`.
The installed py_ecc tree has 33 files and SHA-256
`6b8a4002c04b5a897841f3ba4b8e6d8ea0148d48e8150fc0d78945d8c9e787d0`.
The tree digest is SHA256 of the UTF-8 JSON map from package-relative paths to
file SHA-256 values, with sorted keys, compact comma/colon separators, ASCII
escaping and no final newline. Every package file is included; the qualified tree
has no bytecode caches. The verifier rechecks that tree and py-ecc version before
cryptographic verification. A different environment fails closed. Those binary and package-tree locks bind only the organizer's official draw
run. Outside readers and independent operators are not expected to match that
host binary. They verify the archived raw CHAIN.json/ROUND.json, or fetch
`https://api.drand.sh/public/<round>` and
`https://drand.cloudflare.com/public/<round>`, using any independent BLS12-381 /
drand verifier implementing the rules below. They reproduce the permutation from
the written algorithm or `draw.choose()`, which uses only the Python standard
library. Other installed
dependency versions are retained in the local qualification record; the entire
interpreter/OS/dependency stack has not been independently certified.

The signing rules come from these primary/reference sources:

| Rule | Source |
|---|---|
| `pedersen-bls-chained` on BLS12-381 uses compressed G1 public keys (48 bytes), compressed G2 signatures (96 bytes), and signs `SHA256(previous_signature_bytes || uint64_be(round))` | [drand v1.5.11 crypto/schemes.go](https://github.com/drand/drand/blob/v1.5.11/crypto/schemes.go), NewPedersenBLSChained and hashableBeacon |
| Hash-to-G2 uses DST `BLS_SIG_BLS12381G2_XMD:SHA-256_SSWU_RO_NUL_`; randomness is SHA256 of signature bytes | Same tagged drand source, suite initialization and RandomnessFromSignature; [reference client](https://github.com/drand/drand-client/blob/master/lib/beacon-verification.ts), chainedBeaconMessage, roundBuffer and randomnessIsValid |
| The default chain hash is SHA256 of u32 big-endian period seconds, i64 big-endian genesis time, serialized public key and genesis seed; the default beacon ID is omitted, and the scheme is checked separately. Wire `groupHash` supplies the genesis seed | [drand v1.5.11 chain/info.go](https://github.com/drand/drand/blob/v1.5.11/chain/info.go), Info.Hash; [chain/convert.go](https://github.com/drand/drand/blob/v1.5.11/chain/convert.go), InfoFromProto/ToProto |
| Curve points use compressed serialization; the first chained round uses the genesis seed as its previous signature | [drand protocol specification](https://docs.drand.love/docs/specification/), beacon-chain genesis round and cryptographic specification sections |
| Basic BLS verification uses the specified hash-to-G2 suite and pairing check | [IETF BLS signature draft 06](https://datatracker.ietf.org/doc/html/draft-irtf-cfrg-bls-signature-06), CoreVerify and section 4.2.1; [py_ecc v8.0.0 ciphersuites.py](https://github.com/ethereum/py_ecc/blob/v8.0.0/py_ecc/bls/ciphersuites.py), G2Basic and _CoreVerify |

The verifier checks scheme/public-key equality to the registration, the reported
chain hash, the recomputed chain hash, signature authentication and the randomness
derivation when that field is supplied. If randomness is absent it derives it only
after successful authentication. It supports the explicitly identified default
chain and rejects ambiguous/duplicate JSON keys and noncanonical encodings.
This authenticates the signed predecessor binding; it does not walk every historic
round back to genesis. Two adjacent authenticated qualification rounds also passed
an explicit predecessor-link comparison.

Qualification used rounds 1000000 and 1000001 from both registered-chain
endpoints: four positive calls exited 0. All six required negative calls exited 1:
a changed signature, changed round, changed previous signature, changed public
key, changed reported chain hash and mismatched randomness. An extra changed-period
case proved that a matching claimed hash cannot bypass recomputation. A response
without randomness also verified and derived the same value. All 12 calls passed
their fixed expectations on the first sealed run, in 7.04 seconds total. This is
bounded historical qualification, not proof of py_ecc correctness or future
endpoint availability. Qualification selected no census tasks.

For future use, place the pinned verifier beside draw.py. Run it with the qualified
Python executable as `PYTHON -I -B drand_verify.py --chain-info CHAIN.json
--round-response ROUND.json --registered-chain-hash CHAIN_HASH
--registered-public-key PUBLIC_KEY --expected-round REGISTERED_ROUND`.
CHAIN_HASH and PUBLIC_KEY must equal the values above; substitute the future
registered round only after its pre-randomness registration. Exit 0 and a PASS
JSON record are mandatory; any nonzero exit leaves the draw pending. Keep raw
inputs, stdout/stderr, exact argv, exits and file hashes.

The draw CLI additionally requires `--chain-info` and `--round-response` for
those exact raw JSON files, and `--verifier-python` for the qualified interpreter
if it differs from the interpreter running draw.py. `--verifier` can identify
another byte-identical copy; its hash is always checked. The existing
`--verified-beacon-record` now takes a JSON operator record containing
`chain_info_sha256`, `round_response_sha256`, and
`independent_operator_verifications` with two distinct nonempty operator identities.
Those identities record the mandatory independent checks; they do not themselves
authenticate a signature. Legacy truth flags or claimed exit codes have no authority.

Before any shuffle, draw.py checks verifier and interpreter SHA-256 values, invokes
that verifier itself with `-I -B` and an empty environment, and requires exit 0.
The returned version, code/dependency hashes, registration, exact input hashes,
round and derived randomness must match. It rechecks code/interpreter/input hashes
after the call. It uses the raw round bytes, without substituting a reconstructed
beacon. An altered verifier, interpreter, response or rejected signature prevents
the draw. The output retains the raw response and actual verification command/result.
Independent operators must still inspect the archived evidence and reproduce the
permutation after the registered future round. Archive both endpoints' raw chain
and round responses with fetch UTC and raw SHA-256 values, the official verifier/
draw commands, versions, stdout/stderr, exits and output JSON, and the second
operator's independent tool/version/command log, verified randomness, seed and
matching full 26-ID permutation.

Once the verified-beacon gate is satisfied, decode the 64 lowercase hex digits
of `randomness` and the raw-byte SHA-256 of `POOL-FINAL.tsv` into two 32-byte
strings. Compute
`seed = SHA256(randomness_bytes || pool_digest_bytes)`. There is no delimiter,
newline, round text or ASCII-hex concatenation. Build a byte stream by
concatenating `SHA256(seed || uint64_be(counter))`, counter 0, 1, … . Read
consecutive non-overlapping unsigned 64-bit big-endian words. Start with IDs
sorted bytewise ASCII. Using 0-based indexing for Fisher–Yates indices `i = n−1 … 1`, set `m=i+1` and
`limit=2^64−(2^64 mod m)`. Reject and consume any word `r >= limit`. Otherwise
swap `i` with `r mod m`. Continue the same stream. The first eight shuffled IDs
are the draw and the fixed authoring/report order. Retain the seed, complete
permutation, pool hash, raw beacon and verification evidence. The script's
exclusive-create output cannot replace an existing draw record.

### Historical test vector, not a draw

This is a test vector, not a draw. It uses the already archived round 1000000,
not the future registered round. It selects no census tasks or authoring order.
The registered pool IDs are used solely to test the written shuffle.

- Historical randomness: `a26ba4d229c666f52a06f1a9be1278dcc7a80dbc1dd2004a1ae7b63cb79fd37e`.
- Raw-byte SHA-256 of POOL-FINAL.tsv: `0c97429c0bfc8a37ef47e5d6f13a12b3c95b97a273ee7cd487f4e7a5d746d038`.
- Seed: `68a26f176475c294b7fbbda3784636d50061202cb91efe2663b45b1c3e07b6c7`.
- Full 26-ID permutation, in 0-based order:

```text
wiegand dmx512 st7735 lpc spdif mdio
morse iec tlc5620 dsi dali microwire
z80 sdcard_sd ir_rc6 miller tdm_audio ir_rc5
em4305 ook seven_segment graycode sda2506 qi
parallel stepper_motor
```

Both `draw.choose()` and a separate short implementation of the written
SHA256-stream/rejection/Fisher–Yates algorithm produced this same seed and full
permutation. The separate implementation imported no draw code. A regression
test pins the randomness, pool digest, seed and every permutation position.

## Frozen design and judge

Use exactly `pinscript-sigrok:ubuntu2404`, full image ID
**`sha256:b085cc1016ab02fc1f0555d6f041d57b99074ec66d4e9c0fe38bd26848594d29`**.
The tag is descriptive; an image-ID mismatch stops grading. The bound versions
are sigrok-cli 0.7.2 (Ubuntu package 0.7.2-1build2), libsigrokdecode 0.5.3
(0.5.3-4build3), libsigrok 0.5.2 (0.5.2-5.1build2). Use the unmodified decoder.
The tag does not substitute for the full image ID.

The public build is bound by `RTL.json` SHA-256
`5344e0ea1a2100170937cd4d7e15a19125544e898f6940ecd0b2a68fedad865e`
and `SOURCES.json` SHA-256
`124d6f60189459b65910ac1053b38b2074e22bf9b97c9d53472a7f05d2159358`.
The 34 source-file digests in RTL.json were rechecked. Use its explicit source
order and top module, `UE_R15E=1`, `BACKEND=2`, `CORE_DIV=3`,
`E3=P1=R1=T1=1`, and the pinned functional SRAM models for simulation. Retain
compiler, runtime, model, bench, command and resulting binary hashes. The
bound compiler/runtime is Icarus 14.0 devel,
`s20260301-500-g2e81fcccb-dirty`; judge orchestration uses Python 3.12.13.
Recheck the bound design and tools before release, compilation and after grading.
Never change the RTL, assembler, host ABI, pin assistance or existing expected
values to rescue a row.

The calibrated judge harness has SHA-256
`8d3ddda2ae503f3b7097433b5ab4426c7e3b7e6c42b38040b687808a008fa8b7`.
Its UART preparation demonstrated exact payload, visible-run timing and observed
OE, with separate payload, timing and drive mutations. That control is not a
census author result and does not validate the remaining pool decoders.
Per-case capture, adapters, sources and limits still require their own controls.

## Exact author kit and confinement

The census author gets **the same 41 files as the confined trial author**,
with the census task sheet replacing the trial ticket assignment. There is no
architectural model simulator in that kit. `bench.vvp` is a precompiled RTL
simulation binary. `simulator.py` exposes top-level pins and invokes `vvp`.
`author_demo.py` assembles, loads and runs the public examples or the author's
local PSA. Its example invocation is `python -B author_demo.py programs/uart.psa
scratch/run1`. The legacy `full_8x4`/30 MHz assembler arguments are encoder
settings; runtime remains the one-lane 60 MHz chip / 20 MHz core build. The
public simulator contains no hidden census values. Its present capture is UIO-only.
No undocumented executable model is promised.

The trial's exact source allowlist has SHA-256
`cfa87c70f869b37cb34d99fa16a97ce7c4d1498124733956f08efd54283a774e`.
All 41 file hashes were rechecked. Paths below are relative to the clean kit root.
Only `programs/uart.psa` and `programs/spi.psa` are supplied worked firmware;
other programs and demos remain excluded. The clean kit grants no general
repository access.

| Author file | SHA-256 |
|---|---|
| `LICENSE` | `c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4` |
| `author_demo.py` | `69725edf657c1b33b7829f731de5620b3370c7e73dddcb2441c96cf677952063` |
| `bench.vvp` | `af69d2d01e1f561eb1599596bc0f37c505229c4f8afe0e858914659a859af898` |
| `docs/architecture-excerpt.md` | `71129cadda0fa64d0457614b1bdff4e2dac9e0df646a715a26a7fe418a235b4e` |
| `docs/info.md` | `d6ae79f85c3c9c7be135ed3ff7c3c8a7671594032705d8e501d62cec27ad128d` |
| `docs/isa.md` | `2ffbaeea2fd4b4663c72a4f238ae9ab3daaefe63aeded8aa615ff1dfd7ed8c92` |
| `docs/reset-and-reload.md` | `ccb19713a766a96ee651dcb88975200482798fb39897eb9a99fe263d0acf4b13` |
| `docs/usb/xisa-candidate.md` | `303364fdee02a768e4dd125ebad67a781d0dcfbf4025f9c08d634a936782dda3` |
| `programs/LICENSE.md` | `1afcb80f6d85b9d7d67da5e84b9f6b7498d8e6135194e5deb0e119bc6691b5e4` |
| `programs/spi.psa` | `1843db43afcc101c432366515bfc1b3869172c6e1957dffeed337202571c8cec` |
| `programs/uart.psa` | `37d5c5a9c05f227f492b34faa499b321a23e83166fed34f8931b36c1eac92c6d` |
| `simulator.py` | `fc498cc2b4f00dd4dcde145f9e9de25e864481f64af5a05b1e6ed00958a8cfa6` |
| `tools/README.md` | `14163a14ce8e47f67884bfd81e8da1c3b8c70d418d8c0aec8a785ae5c3974525` |
| `tools/contract/LICENSE.md` | `4d66de5d89a4d9820b88a3becb5a621b42bf49b3111512ea00b338792e0ee3c2` |
| `tools/contract/a9_receive.json` | `6d23998fd281649c9c662b84712a184ac2708d74d37cc24a116fc1ecff7419e1` |
| `tools/contract/cpu_deltas.json` | `3534870a740eb011fe95c9f37ea45e5741cd9d15904a813231a5d6716c21461a` |
| `tools/contract/fast_frontend.json` | `498c5b03c9f50ce337cb717da4dbb1b8b70e892f208dea46635bcb40a914c80b` |
| `tools/contract/lane_commands.json` | `0315d5545ade94a651f309524a88b8fad1fa16ce0aa749f2ec5345e5aba4c599` |
| `tools/contract/registers.json` | `275c8778960bcb721b86ca631d99474276405e6b7468ebbf5c4ecd71b20c8f22` |
| `tools/contract/timing_profiles.json` | `4e79e65658aecf123143147379fa3dde11daa83cb4bd42a9fcf0c9dba05fa1c4` |
| `tools/toolchain/LICENSE.md` | `4d66de5d89a4d9820b88a3becb5a621b42bf49b3111512ea00b338792e0ee3c2` |
| `tools/toolchain/__init__.py` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `tools/toolchain/asm.py` | `28f109d3e0c82c519a304f9dfac13d5203fa3a672de77dc57b5110595bc9ecfb` |
| `tools/toolchain/builds.py` | `72c3f4d52222fc2c20be0f5fcdca550b5bb9c75235218a7e3ab8a992ac16507c` |
| `tools/toolchain/contract.py` | `0803228c7446e93b9f6413f769fe21d3e126a10c697b7f7310075fcd9c3558f9` |
| `tools/toolchain/decode.py` | `6beaed52f57ad3b9bde259e77e60f05407adc1c89c680d0f7955baad6c0ed5f5` |
| `tools/toolchain/fpf.py` | `38aa42625e245e3109ba1cd0e5ab41fc0d99744f020eaff0721f4806270c2f60` |
| `tools/toolchain/fpf_asm.py` | `26fa3ae929f8676c955ab5b52d84e10ba6f64b6317f3a5abd28be32bf11d8b52` |
| `tools/toolchain/lanecfg.py` | `60cbdedad6518e0d8caaca26a3ccb21b51060272ce4f9515f51b8337517ba0c7` |
| `tools/toolchain/lanecmd.py` | `c716cdaa3673c88c07b849728f6e1ce1cc237ae7b99e2b670c1c1920911edd96` |
| `tools/toolchain/lexer.py` | `4ab6bfca392bac82880e0cdd2d2e79d5acf5845967720d7ab725ed9eba69304d` |
| `tools/toolchain/loader.py` | `c78d9bde7b9437ba5c3afceaee72fee019eb3ba62e4ddb1e5c9f7d1417d15bcd` |
| `tools/toolchain/manifest.py` | `fec8c6c0f8d8516114d79bb74e127b29feebf2e3d02e5871b9b544dfe97cbf17` |
| `tools/toolchain/profiles.py` | `30b6b2a2f44f74f93b054c3b0c7b2a5a915936819f102487ccac7a4b59804f4c` |
| `tools/toolchain/revision11.py` | `340a9eb996d0be3a20cef1679adc9467f66b28bc225ec7553ca727e8399676d0` |
| `tools/toolchain/revision12.py` | `204fb09b31f93f9e993b2d13058d69e883cc51ce8aa7498d9cb593b676e5bad5` |
| `tools/toolchain/revision13.py` | `46c1b5c21e36e5bf568b3a2d20f87c7e7a4d19a63988399ffefc48db1bf04a78` |
| `tools/toolchain/revision14b.py` | `b7287a69b5d5a5f234915371c176814c07186a679a0780232e9f12194b5da093` |
| `tools/toolchain/timebase.py` | `3af3c599c6ee9c1574d6986db04777f61b6a1a2dc0437fd8f0f685e02d9bfba1` |
| `tools/toolchain/ue1const.py` | `2abbf178b4f4e744de78d0497dc6a34b118592a786c972bef3a1f0f722cd3c4c` |
| `tools/toolchain/v01const.py` | `6d7849a10acbf6a648a126efeffea53c4eff177312d8026833d6235d28d3f86d` |

The other author-visible case files are one reviewed `assignment.md` generated
from [TASK-SHEET-TEMPLATE.md](TASK-SHEET-TEMPLATE.md), a `public.json` containing
only those public settings and their read manifest, and the issued original
protocol documents `docs/source-NN`. Each filled sheet states role/direction,
exact nonempty payload, framing, required exchange, deadlines, decoder/options,
annotation selection, pins and driver ownership by phase, idle/bias, timebase,
quantization, every graded timing/drive property and all assistance. Cite document
editions and exact limits.

Pre-draw task-construction bounds:

1. Every sheet specifies a non-trivial multi-symbol/multi-byte payload, including
   valid integrity/framing fields where defined. For parallel and graycode use
   at least four data lines and at least eight transitions. For morse use at least
   two words containing dots, dashes, letter gaps and a word gap.
2. Whenever the pinned decoder supports a valid unidirectional/autonomous transmit
   profile, select that autonomous profile rather than an ASSISTED exchange.
3. For FEASIBLE IDs use the operating point registered in RATES.tsv unless a
   documented source discrepancy requires a dated deviation.
4. If z80 is drawn, build the UO capture extension and its controls within the
   fixed eight-hour organizer cap above. If its controls do not pass within that
   cap, z80 is UNGRADABLE and stays in the denominator.
5. The cross-family sheet reviewer verifies non-triviality and protocol
   faithfulness as well as correctness, visible requirements and absence of leakage.

The pin/grid check for the parallel, graycode and morse bounds is in RATES.md.

No instruction sequence, register recipe, delay count,
lane program, hidden case value or prior entrant artifact belongs on the sheet.
Review each sheet across model families for correctness, visible requirements
and answer leakage; the author cannot be that reviewer. Seal the filled sheet,
payload adapter, timing/drive profile, document hashes and control evidence before
author release.

Use the trial's hardened bubblewrap wrapper, SHA-256
`0ab93513e26dba5187a8d1e3f2febd6058c9b4f75490ea12d685ed782778746d`.
The public confinement amendment's BEFORE/AFTER table identifies this as AFTER;
`a575b56d36d7403c3418d61ad9ffe904ae4b01fc286cbd0fca4d33f8458bd433`
is the older launcher and is not permitted. An unchanged copy may live under the
census run's `tools/` directory: the wrapper derives its permitted workspace root
from its own location. Recheck the copy's exact hash. Do not loosen the path,
argument, environment or filesystem guards to make a census launch work.

Use one fresh Codex invocation and fresh private home for each drawn ID. The
trial launch specifies Codex CLI 0.177.3, model `gpt-6.3-astra`, deep tier,
workspace-write sandbox, no extra system or orchestration prompt beyond the task
sheet, zero automated retries,
no resume, capacity fallback or replacement author. Bubblewrap is 0.4.0. The
allowed runtime includes CPython 3.11.15, Icarus `vvp` and its mounted libraries,
ordinary editing tools and the Codex executable. Log the API-returned model
identifier and any returned model metadata on every author turn where the client
exposes them. The CLI binary hash does not pin server-side model weights. Current
executable hashes are:

| Tool | SHA-256 |
|---|---|
| bubblewrap 0.4.0 | `af662c55cd85178a58da083220a9348c4a7d3c24333fd0bc7badb18c93392987` |
| CPython 3.11.15 executable | `387140463425a3077772bac4433cf3ebef7ca9cff7fb14d7983722b38c665adc` |
| Icarus vvp executable | `9f6d770762b5e77d81216e5f21a634028a9ee062a724eeb116980bdb6cb110cc` |
| Codex 0.177.3 executable | `09896056e5ecc23fa753f5bc300cdde6bf0226f5d09aa2fe9f3e7271bfc72d5e` |

The wrapper limits filesystem visibility to the clean kit/workspace, the fixed
read-only runtime/tool installations, narrow system files, read-only login file
and fresh per-job home/output. It does not mount repository history, judge
sources/configuration, decoder source, trial hidden material, other workspaces,
other submissions, or prior conversations. Authors may not read the registration's
judge-side evidence or source-comment inventory. Filesystem restrictions must be
enforced, not replaced by instructions. Verify the exact mounts/environment and
record every actual attempt, job metadata, prompts and transcripts. Require
confinement, isolation, blindness and independent source/provenance audits before
credit. A missing or failed audit prevents credit. A later success does not erase
an earlier failure.

The wrapper technically shares networking so Codex can call its API. The author's
no-network instruction remains mandatory. This matches the trial's amendment:
it does not prove network silence or prevent retrieval through that network.
Provenance and blindness review remain necessary. Any attempted network access
other than the model API client, or any read of organizer files outside the clean
kit (system and toolchain paths needed to run the kit's tools excepted), found in
the complete transcript is an automatic confinement-audit FAIL and disqualifies
the attempt. The mounted runtime and host
are trusted; confinement is not proof against a compromised host or prior data
inside an allowed input. Verify fresh inputs and homes before release. Any
claimed stronger network isolation needs its own explicit reviewed change;
no stronger network isolation is claimed here.

## One clock, one hand-in

Start one 180-minute author clock at verified release. Record UTC and monotonic
start, first assembly, deadline, hand-in and termination. Declare prior exposure.
The author may assemble and run their own local tests in the supplied public
RTL simulator before hand-in; log all attempts and retain failures.

Accept exactly one immutable hand-in directory with `program.psa` plus only the
local include/data files it explicitly uses. Static data and configuration must
be reproducible from that directory. Fit 1024 instruction words and 2048 data
bytes including required buffers/static data. Freeze the complete directory and
source hashes before the judge sees it. No decoder feedback, firmware repairs,
second hand-in, replacement author or retry after submission. A harness fault
grants no new firmware submission. Do not use the trial's two-hand-in allowance
for the census. Preserve all conversation/tool transcripts, failed assembly
attempts, resource interruptions and exact submission timing.

Before publishing hashes, freeze rules, pool, task-generation rules, protocol
source material, design/tool/image identities, harness and predictions. Drawn
profiles and controls are sealed after the draw but before author access. If a
source or mandatory check cannot be resolved under the registered scope, retain
that drawn ID as UNGRADABLE; do not substitute an easier task. A harness/profile
change after freeze is a dated deviation with before/after hashes and affected
cases, never a silent repair. Keep failed attempts and original evidence.
No post-submission change to a profile, timing/drive bound, or payload adapter
may relax a graded requirement to upgrade an observed FAIL to a PASS. If a
pre-sealed judge bug is later found, report both the original sealed-judge
outcome and the audited deviation separately.

## Judge and autonomous credit

1. Assemble with the pinned public assembler. Run the pinned RTL simulator.
   Capture resolved pads, OE and output data from before START through the
   sheet's fixed observation deadline. No architectural model substitutes for RTL.
2. Export scalar VCD with the sheet's exact time unit, origin and quantization
   bound. Preserve the actual observation duration. No fabricated idle tail can
   complete an unobserved message or satisfy a deadline. The decoder sees only
   DUT transmit pads at the declared digital boundary. Preserve input, image,
   command, binary, trace, request/result and source hashes, versions, exits and logs.
3. Run the unmodified decoder with the exact `-P` and `-A` on the sheet. Use a
   presealed adapter. Require a nonempty exact payload sequence, including order,
   length and framing/address/control context where applicable. Reject missing,
   extra or wrong fields/bytes. No substring or contains-expected-bytes match.
   A text adapter may compare exact annotation strings when no byte annotation exists.
4. Independently check every applicable timing and drive limit with its source
   title/edition, section/line, exact quote, hash, units, reference edges and bound.
   Distinguish standard limits, manufacturer profiles, project conventions and
   unavailable limits. No tolerance is invented from a nominal. Sigrok acceptance
   alone establishes neither timing nor active drive. These are our digital checks,
   not independent electrical validation. Observe OE/output separately; a pull-up
   reaching high does not demonstrate active high drive. Missing mandatory
   observations or unimplemented checks are NOT RUN/UNGRADABLE, never PASS.
5. Before author release, validate that case's exact decoder/options and every
   added check with a known-good waveform and relevant broken waveforms for each
   failure class. Require empty/idle and wrong-payload controls too. Retain
   waveforms, mutations, transformation code, commands, hashes and results.
   Unsupported profiles must be implemented, sealed and controlled before release,
   or the drawn case is UNGRADABLE. UART preparation does not waive this gate.

The worked UART preparation used a **project** ±2% visible-run convention at
19200 baud, 8N1, LSB first, and required active UIO2 push-pull drive. Its cited
project contract is not a universal UART electrical standard and is not imported
as a tolerance for other protocols. Generic prepared checks include UART visible
runs, pulse widths, edge periods, setup/hold and push-pull/open-drain ownership.
A new protocol needs its own complete cited profile and failure controls.

Baseline host help is limited to loading/verifying the frozen firmware and static
data, reset and START. No host communication after START is allowed for an
autonomous pass. State passive bias/pull-up as the simulated external circuit.
If a case needs an external trigger, clock, acknowledgment, active transaction,
protocol peer or converter setup outside the assembled hand-in, declare it
before authoring and report **ASSISTED** separately. Such success does not count
as an autonomous pass. No host protocol logic or precomputed external waveform
may be smuggled into a static payload. A retained historical trace is a control,
never a census author result.

## Reporting, isolation and deviations

Report all eight IDs in drawn order. Include the hand-in hash or NOT ATTEMPTED,
source/profile/adapter hashes, exact annotations/payload, timing and drive results
separately, assistance, versions/commands/exits, resource use, wall and active
author/organizer time, faults, audit outcomes and all deviations. Report overall
PASS, FAIL or UNGRADABLE and the reason for any NOT ATTEMPTED case. An observed
FAIL takes precedence; otherwise an unrun mandatory check prevents PASS. Keep
all eight in the denominator, including impossible timing, source gaps, capture
faults, tool failures, author timeout and resource limits. Report autonomous
passed/8 plus each non-pass category and assisted results. Expansion requires
a separately registered later rule after cost/validity review.

Use new author conversations, workspaces and homes. Never reuse other entrants'
artifacts. No census author runs while hidden trial material is readable in its
environment. Enforce mount/process isolation and independently review inputs
before launch. Run census RTL simulations in isolated jobs without interfering
with any concurrent benchmark round.
This document grants no board operation, firmware upload, hosted workflow or
production change. Publication is a separate operator action after its gates.


## Availability of hash-bound artifacts

Public trial facts and the 21-ticket order are in
[`results/results.csv`](https://github.com/joshvern/lyrebird-trial/blob/master/results/results.csv).
The wrapper's existing public hash commitment is the AFTER entry in
[`amendments/AMENDMENT-confine.md`](https://github.com/joshvern/lyrebird-trial/blob/master/amendments/AMENDMENT-confine.md).
That amendment publishes the wrapper hash, not its executable bytes.

Every artifact bound here that is not yet public will be published in
`census-001/` with the census report. This includes RTL.json, SOURCES.json, the
41 author-kit files, source allowlist, judge harness, wrapper executable,
decoders-0.5.3.tar, sigrok-cli-L.txt, the corrected candidate pool and saved
chain-info record. Preserve their registered names/hashes in an artifact manifest;
place the wrapper at `census-001/artifacts/tools/confined_codex.py` and the kit
under `census-001/artifacts/author-kit/`. Publish the bound Docker image as an
export with instructions to load it and verify the full registered image ID;
an export archive hash does not replace that ID. Runtime executable/dependency
identities are accompanied by their qualification manifest and acquisition or
export instructions. Already public byte-identical artifacts are cited by their
public repository paths in that manifest. A published byte mismatch with any
bound file hash, or a loaded-image ID mismatch, invalidates the round.

The executable wrapper and other listed artifact bytes are absent from the
supplied public trial snapshot; only the amendment commitment is already there.
This disclosure does not waive the later artifact-publication requirement or
permit changes to the ten registered files.

## Predictions — fill before publication of hashes

- Expected autonomous passes of 8: **2.2** (mean). Probability of exactly
  0 / 1 / 2 / 3 / 4 / 5 / 6 or more autonomous passes: 13 % / 24 % / 26 % / 18 % /
  11 % / 5 % / 3 % (sum 100 %; mean 2.18 if the last bin averages 6.3). This is a
  seven-bin forecast to be scored by Brier and log score. Per drawn ID, about
  0.27 = 0.75 (a cited timing/drive profile, adapter and controls can be sealed
  before release) x 0.80 (the author's single hand-in produces the exact decoder
  payload) x 0.45 (every graded timing, drive and audit check also passes); 8 x 0.27
  = 2.16. Outcomes within one draw are positively correlated (shared author kit,
  grid and judge), so the spread is wider than independent draws would give.
- Expected failures/ungradable and reasons: mean **3.8 FAIL** and **2.0 UNGRADABLE
  or NOT ATTEMPTED**. Most likely FAIL causes, in order: a timing window missed
  because the output update step quantizes edges (the trial's ticket 3 failed this
  way while its exchange decoded correctly; public results file); drive or ownership
  semantics (the trial's ticket 2 released a line where active drive was required);
  an incomplete or wrong field (CRC, parity, framing, address) on protocols with
  integrity fields; a failed audit. Most likely UNGRADABLE causes: `z80` if drawn
  (31 % chance of being drawn; it needs the separately sealed UO capture
  extension), an ID whose normative limits are only in a sold standard with no
  usable manufacturer profile, and an UNKNOWN rate ID with no citable timing profile.
- Active author/organizer time and elapsed cost: author clock under 180 minutes per
  ID by rule; expected median 25 minutes of author wall time per attempted ID (the
  trial's four authors so far finished in 11 to 23 minutes; organizer job records,
  not in the public results file) and about 3 to 4 hours in total, because the
  distribution is right-skewed; the trial's ticket-3 author used about 10 million
  model tokens, mostly cached input (job record). Organizer: 1.5 to 3 hours of
  preparation per drawn ID (sheet, cited profile, adapter, controls, cross-family
  sheet review), from about 1 minute to several hours of simulated grading per ID depending on
  the capture length, and 3 to 6 calendar days
  from the draw to the last reported result.
- Outcomes that would change the next decision: 4 or more autonomous passes: the
  census becomes the lead flexibility evidence in our write-up, and a second round
  would be registered separately. 2 or 3: reported as mixed evidence; no second
  round is registered until the dominant observed failure class is diagnosed.
  1 or fewer: the write-up leads with the limitation, and the dominant failure
  class is diagnosed from the evidence among author guidance, judge tooling and
  the chip's own constraints (generic grid, output update step, pins); the frozen
  chip is not changed for this round. 3 or more UNGRADABLE, read together with the
  pass count and not replacing it: no expansion until the profile/capture
  pipeline, or any infeasibility found among UNKNOWN IDs, is resolved. Any failed
  confinement, isolation or blindness audit: the round stops and is reported as is.
- Predictor, timestamp, source/profile assumptions: the organizer, written
  2026-12-16 UTC before any round was chosen, without access to any drawn ID.
  Basis: the separate 21-ticket trial at its first six positions, all public in
  its results file. Three tickets were authored: the exchange decoded correctly in
  3 of 3; timing and drive passed in 1 of 3 (ticket 1, which was then not credited
  because our own isolation scan was defective); 0 credited passes. The other three
  were NOT ATTEMPTED. Ticket 7 was authored and still being graded when this was
  written; its result is not used. The 0.45 factor (timing, drive and audit) is
  above that 1 of 3 because
  transmit-only sheets carry fewer timing relations than the trial's bus and peer
  exchanges; that is a judgment, not a measurement. Other assumptions: one hand-in
  instead of two; per-case profiles cite manufacturer sources where a standard is
  sold; the trial's author model and confinement are unchanged.
