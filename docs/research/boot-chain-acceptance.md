# Boot Chain & Acceptance — `bueller` (Evidence Map)

Paper research only (2026-12-28). Off-device: repository documents, the
official 5.2.7.4 package inventory, mainline kernel sources, AOSP/Qualcomm
public documentation, reputable secondary research. Labels: **Verified** =
directly observed in primary artifacts/docs; **Reported** = credible
secondary/community sources, not reproduced here; **Hypothesis** = inference
labelled as such; **Unknown** = not established. Companion docs:
[signing safety case](signing-safety-case.md),
[fuse-readability study](fuse-readability-study.md),
[boot safety gates](BOOT_SAFETY_GATES.md). Nothing here is a boot procedure.

## Stage-by-stage evidence

| Stage | Present on bueller? | Responsibility (as far as evidence goes) | Evidence tier |
| --- | --- | --- | --- |
| BootROM / PBL (on-die ROM) | Assumed by platform design; not directly observable in any package | Qualcomm-generic: first code, loads/authenticates SBL | **Reported** (generic Qualcomm chain design, Quarkslab 2019 describing Qualcomm docs; no bueller ROM dump exists in this project) |
| SBL1 | **Verified present** — `images/sbl1.mbn` (79,888 B) in official package; partition `sbl1` | Strings reference `secboot3/hw/msm8960/sbl1` sources — secure-boot generation 3 for MSM8960. Detailed duties *Hypothesis* from naming/generic chain | Presence **Verified** (package); duties **Hypothesis** |
| SBL2 | **Verified present** — `sbl2.mbn` (137,320 B) | As above (`secboot3/.../sbl2`) | Presence **Verified**; duties **Hypothesis** |
| SBL3 | **Verified present** — `sbl3.mbn` (309,728 B) | As above; string `PlatformInfoVersionOverride` present | Presence **Verified**; duties **Hypothesis** |
| TrustZone (`tz`) | **Verified present** — `tz.mbn` (215,728 B) | Strings: `tzbsp_rollback_blow_tzapp_version`, `failsafe_image_max_version`, `image_version` — a rollback/version mechanism exists in this build. Which counters, fuses, or policies it enforces on bueller: *Unknown* | Presence + string inventory **Verified**; policy **Unknown** |
| RPM (`rpm.mbn`) | **Verified present** (144,748 B) | Generic: resource/power management firmware (name + platform convention) | Presence **Verified**; bueller-specific duties **Hypothesis** |
| `aboot` (LK) | **Verified present** — `emmc_appsboot.mbn` (604,692 B) written to `aboot` partition | Strings: `Lab126 Bootchain CA0`, `target/msm8960/atags.c`, GPT/MBR read paths, OpenSSL sources, and `ERROR: Boot Invalid, RSA_KEY is NULL!`. Establishes: ATAG handoff to kernel, GPT-aware storage access, an RSA verification path exists in this build. Acceptance policy for custom images: *Unknown* | Presence/strings **Verified**; acceptance **Unknown** |
| Fastboot/EDL interface | Toolkit tested unit: no usable fastboot/EDL (`adb reboot edl` → normal Lab126 ADB) | — | **Reported** (single tested unit) |
| `boot` (kernel+ramdisk) | **Verified** — stock `boot.img` parsed: header v0, page 2048, kernel 3.4.0-perf gzip zImage at `0x80208000`, ramdisk, `tags_addr 0x80200100`, cmdline with `androidboot.selinux=enforcing`; **no appended DTB** | Loaded by aboot (generic Android flow; ATAGs per `atags.c`) | Format **Verified** (measured); loader behaviour **Reported**-generic |
| `recovery` | Partition exists (2014 GPT table). No recovery image in the 5.2.7.4 update package | Behaviour on 5.2.7.4 *Unknown* (incl. the updater's `51.1.`-fingerprint `last_force_verify` cookie observation — effect *Unknown*) | Partition name **Reported** (2014) + package absence **Verified**; behaviour **Unknown** |
| Modem (`NON-HLOS.bin` → `modem`) | **Verified present** (8,357,376 B) | Generic: baseband firmware; stock ramdisk mounts it vfat at `/firmware` | Presence **Verified** |
| Splash screens | **Verified present** (480p/720p/1080p images) | Generic boot-logo display | Presence **Verified** |

Generic Qualcomm chain shape (bootROM → SBL1/2/3 → TZ/RPM → aboot → kernel)
matches the partition names, but the *order*, signature checks per stage,
and failure behaviour **on bueller** are **Hypothesis** inferred from
platform convention + names — no primary bueller boot trace exists.

## Image formats (known)

- **Android boot image v0** — *Verified* for stock `boot.img` (measured
  header). AOSP documents v0 as the legacy format for Android ≤8
  (pre-header-versioning); the header carries kernel/ramdisk load
  addresses, page size, `tags_addr`, product name, cmdline — and **no
  signature field**. Integrity of a v0 image is therefore entirely a
  function of whoever loads it, not of the format.
- **Qualcomm MBN images** (SBL/TZ/RPM/aboot payloads) — container files
  in the official package (*Verified* presence/sizes/hashes in the
  [firmware inventory](firmware-5.2.7.4-inventory.md)). Their internal
  signed-image structure is a Qualcomm platform convention (*Reported*
  from generic Qualcomm documentation/research); bueller-specific
  segment/policy details *Unknown*.
- **GPT partition table** — *Reported* (single 2014 unit listing);
  partition *names* corroborated by the 5.2.7.4 package's updater
  mapping and stock ramdisk by-name mounts. Per-unit sizes on current
  builds *Unknown*.
- **Block-OTA transfer-list format** (`system.new.dat`) — *Verified*
  by reconstruction (v3 list, erase/new ranges).

## Signature verification — what is actually established

- An RSA verification **code path exists** in the shipped aboot
  (error string) — *Verified presence*, nothing about its policy.
- TZ contains rollback/version-enforcement **machinery** (strings) —
  *Verified presence*, mapping to fuses/counters *Unknown*.
- SBL1/2 strings place the chain in Qualcomm's **secboot3** generation
  for MSM8960 — *Verified string provenance*; secboot3's public
  documentation describes fuse-anchored root-key hashes for the
  platform family (*Reported*, generic Qualcomm material; bueller's
  enrolled state *Unknown*).
- Package-level signing (SignApk/Lab126) is a *separate* layer
  (updates), fully treated in [signing-safety-case.md](signing-safety-case.md).
- Historical unlock work targeted bootloader generation 51.1.0.2 and a
  2014-reported signature-parsing flaw (CVE-2014-0973) — *Reported*,
  historical only; **no evidence** any of it applies to 51.1.4.1+ units.
- Downgrade/eFuse barrier for 51.1.4.1+ — *Reported* (2014–2015 press/
  community + toolkit), mechanism *Unknown* (see fuse study).

## What would resolve the unknowns (safely)

1. **Generation census without device risk:** identify, from update
   history documentation alone, which builds map to which bootloader
   generations — still no per-unit fuse read claimed safe.
2. **Static aboot analysis limits:** version strings and symbol presence
   (done); deeper binary interpretation stays descriptive — acceptance
   *policy* cannot be proven from strings.
3. **Primary Amazon/Qualcomm documentation** for MSM8960 secboot3 image
   authentication semantics, if located in vendor-published form.
4. A future, separately authorised read-only device inventory (build
   identifiers only) — does not resolve acceptance, only unit classification.
5. Anything beyond classification (acceptance probing) is gated work
   under [BOOT_SAFETY_GATES.md](BOOT_SAFETY_GATES.md) G1 — not planned here.

## Sources

| Source | Publisher / type | Accessed | Supports | Tier |
| --- | --- | --- | --- | --- |
| Official 5.2.7.4 package inventory (this repo) | Primary artifact analysis | 2026-12-28 | Stage images, hashes, updater mapping, boot.img header, strings | Primary (artifact) |
| Toolkit README + `compatibility.md` | Community project docs (github.com/Delitants/firetv-bueller-toolkit) | 2026-12-28 | Locked chain, EDL/fastboot test, eFuse report summary | Secondary |
| AOSP "Boot image header" | Google/Android Open Source Project, https://source.android.com/docs/core/architecture/bootloader/boot-image-header | 2026-12-28 | v0 format semantics, versioning history | Primary (platform) |
| Quarkslab, "Analysis of Qualcomm Secure Boot Chains" (2019) | Independent security research, https://blog.quarkslab.com/analysis-of-qualcomm-secure-boot-chains.html | 2026-12-28 | Generic Qualcomm chain shape, root-cert-hash-in-fuses concept (quoting Qualcomm overview) | Secondary |
| Qualcomm "Secure Boot and Image Authentication" PDF + docs.qualcomm.com secure-boot guides | Qualcomm (vendor) — located via search; direct fetch returned no content on 2026-12-28 | 2026-12-28 (search only) | Existence of vendor secboot documentation; snippet-level claims only | Primary but **not inspected** — flagged |
| freedreno wiki Fire TV page (2014) | Community wiki | 2026-12-28 | 2014 GPT table, CVE-2014-0973 attribution | Secondary |
| AFTVnews/SlashGear/XDA 2014–2015 (via boot-process.md) | Community/press | earlier passes | eFuse downgrade barrier, generations | Secondary |
