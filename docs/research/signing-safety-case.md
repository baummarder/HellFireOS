# Signing & Verification Safety Case — `bueller`

Conceptual/documentary analysis (2026-12-28). No bypass work, no key
extraction instructions, no secure-boot modification guidance — by design.
This document separates four layers that are routinely conflated.

## The four layers

| Layer | Question it answers | Bueller status |
| --- | --- | --- |
| 1. Package integrity | "Is this file bit-identical to what was published/downloaded?" | **Established** for our copy (below) |
| 2. Package authenticity | "Did the claimed signer actually sign this package?" | **Partially established** — certificate identified, full verification not performed |
| 3. Boot image acceptance | "Will the boot chain execute this kernel/ramdisk?" | **Unknown** — no acceptance path established (Gate G1) |
| 4. Device trust state | "What do this unit's fuses/keys/policy permit?" | **Unknown** per unit; no safe read established (fuse study) |

### 1. Package integrity — established, and its limits

Our copy of `update-kindle-bueller-51.6.5.6_user_656639420.bin` (457,220,693 B):
MD5 `9d6381af3959c53032be5ebf5be4b862` **matches the independent FTVDB
metadata record** for build 656639420; SHA-256
`852c8956…4442` recorded and re-verified after every copy; all 29 ZIP
entries pass CRC on read. This establishes: *our file == the file FTVDB
recorded* (transfer/copy fidelity). It does **not** establish authenticity:
MD5 is collision-broken and was used here only as a fingerprint against a
third-party record; FTVDB is a metadata aggregator, not the signer; a hash
match says nothing about who originally produced the bytes.

### 2. Package authenticity — identified signer, verification incomplete

The package is a SignApk-signed full OTA. `META-INF/CERT.RSA` contains a
self-signed Lab126 certificate (`CN=lab126, OU=Lab126, O=Android, C=US`,
valid 2011-09-07 – 2039-01-23) — *Verified by parsing the embedded
certificate*. `META-INF/com/android/otacert` is also present.

Concepts (AOSP): an OTA package's signature is checked by *recovery*
against the OTA certificate built into the recovery image — the trust
anchor is whatever keys recovery was built with, not the certificate
file(s) inside the package being checked. A self-signed cert proves
nothing by itself; chain-of-trust terminates in the recovery image's
built-in keys. For bueller: recovery image contents/keys are *Unknown*
(no recovery image in the update package; none analyzed from a device).

Not performed: cryptographic verification of the package signature
(no `apksigner`/JAR verification run). Until that is done, layer-2 status
is "**signer identified, signature not verified**" — recorded honestly in
firmware provenance (`~/Development/HellFire/firmware/README.md`).

### 3. Boot image acceptance — the format carries no signature; the loader is the policy

Android boot image **v0** (stock bueller format, *Verified* measured) has
no signature field (AOSP boot-image-header documentation): kernel/
ramdisk integrity at boot depends entirely on the loading chain
(aboot/secboot checks), not the container. Modern Android Verified Boot
(AVB, Android 8+/Treble era, vbmeta/chained partitions, rollback indexes
in fuses) **does not apply** to this pre-Treble Android 5.1 device — citing
AVB rollback-index mechanics for bueller would be anachronistic. Bueller's
era mechanism is the Qualcomm secboot generation visible in SBL strings
(`secboot3`), whose per-stage policy on this device is *Unknown*
(see [boot-chain-acceptance.md](boot-chain-acceptance.md)).

Integrity ≠ authenticity ≠ acceptance: a bit-perfect copy of a signed
package (layers 1–2) still tells us nothing about whether a *different*
(custom) boot image would be accepted (layer 3), because acceptance is a
loader-policy decision anchored in device state (layer 4).

### 4. Device-specific trust state — unknown per unit

Generic Qualcomm secure-boot design (vendor documentation as summarised
in independent research): a root public key resides in bootROM, its hash
is commonly blown into fuses, and each stage authenticates the next;
anti-rollback fuses/version counters are part of the platform concept.
Qualcomm's own current secure-boot guides (located 2026-12-28 via search;
direct fetch returned no content — **not inspected**, flagged in sources)
describe QFPROM fuses including root-certificate hash and anti-rollback
fuses for modern platforms. Whether/how that maps to APQ8064 secboot3
units, which bits Amazon burned, and current per-unit state are
*Unknown* / *Reported* only (51.1.4.1 eFuse reports). The
[fuse-readability study](fuse-readability-study.md) assesses read safety;
its conclusion is that no safe read is established.

## Safety case statement

- We can prove our *research copy* is intact (layer 1). We cannot prove
  who signed it beyond certificate identification (layer 2 incomplete).
- Nothing in layers 1–2 establishes any custom-boot acceptance (layer 3),
  and layer 4 is unknown per unit. Therefore **no boot experiment is
  justified by anything in this repository** (Gate G1 NOT PASSED).
- MD5/SHA-256 results must never be quoted as authenticity or acceptance
  evidence in future work. The correct quotable statements are the ones in
  the table above.
- Completing layer 2 (signature verification) is safe, off-device,
  arithmetic-only work and is a legitimate follow-up; it would still not
  change layer 3/4 status.

## Sources

| Source | Publisher / type | Accessed | Supports | Tier |
| --- | --- | --- | --- | --- |
| Official 5.2.7.4 package + FTVDB metadata record | Artifact + aggregator record | 2026-12-28 | Layer 1 (hashes), cert identification | Primary artifact; secondary record |
| AOSP "Boot image header" | Google AOSP, https://source.android.com/docs/core/architecture/bootloader/boot-image-header | 2026-12-28 | v0 format has no signature; header versioning history | Primary (platform) |
| AOSP "Android Verified Boot" (search-level) | Google AOSP, https://source.android.com/docs/security/features/verifiedboot/avb | 2026-12-28 (search) | AVB is Treble-era; *not* applicable to bueller — cited for the negative claim only | Primary (platform), snippet-level |
| Quarkslab Qualcomm secure-boot analysis (2019) | Independent research | 2026-12-28 | Chain-of-authentication concept, root-cert hash in fuses (their summary of Qualcomm overview) | Secondary |
| Qualcomm secure-boot guides/PDF (docs.qualcomm.com / qualcomm.com) | Qualcomm vendor | Located 2026-12-28; fetch returned no content | Existence of vendor secboot/fuse documentation for modern platforms | Primary but **not inspected** — flagged, snippet-level only |
| Toolkit compatibility notes | Community project | 2026-12-28 | eFuse/downgrade *Reported* claims | Secondary |
