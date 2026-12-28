# Vendor Blob Manifest — Stock Fire OS 5.2.7.4 (656639420)

Host-only inventory of proprietary components in the official package
(`update-kindle-bueller-51.6.5.6_user_656639420.bin`, Fire OS 5.2.7.4
build **656639420** — not the distinct 656638920 build). Full machine
manifest lives **outside the repo** (workspace firmware must never be
committed):

- CSV: `/home/leander/Development/HellFire/firmware/analysis/vendor-blob-manifest.csv`
- JSON: `/home/leander/Development/HellFire/firmware/analysis/vendor-blob-manifest.json`
- Summary: `/home/leander/Development/HellFire/firmware/analysis/vendor-blob-summary.md`
- Extracted tree: `/home/leander/Development/HellFire/firmware/extracted/`
- Generator: `scripts/manifest_vendor_blobs.py` (repo)

## Headline numbers

**248 relevant components, 55,905,290 bytes** (incl. 32 symlinks whose
hash covers the link-target string). By subsystem: firmware 51,
unknown-vendor 41, drm-content-protection 33, audio 24, media-codec 22,
kernel-module 21, wifi 17, hal 11, graphics 10, sensors 7,
bluetooth 6, secure-world 3, thermal 2. Every row carries path, size,
SHA-256, ELF32/ARM typing (149 ELF32-ARM), heuristic subsystem,
needed-by guess (both 95 / HellFireOS-downstream 74 / unknown 79),
device-specific flag (15 rows), and conservative licence fields.

## Key component groups (paths are in-firmware `/system/...`)

- **Graphics:** `/system/vendor/lib/egl/libEGL_adreno.so`,
  `libGLESv1_CM_adreno.so`, `libGLESv2_adreno.so` (1,284,588 B),
  `libq3dtools_adreno.so`, `libadreno_utils.so`; HALs
  `gralloc/hwcomposer/copybit.msm8960.so`.
- **Wi-Fi:** `ath6k/AR6004/hw3.0/fw.ram.bin` (59,008 B, the only regular
  AR6004 payload), `bdata.bin_usb/_sdio`; hw1.3 names are symlinks to
  absent `*_usb` targets; `softmac.bin` → per-unit
  `/persist/data/macaddr/softmac.bin` in every hw dir.
- **Modem-partition firmware** (`/firmware/image/*`, from `NON-HLOS.bin`
  FAT image): `q6.*` (b03 = 5,322,032 B), `dxhdcp2.*`, `tzapps.*`,
  `webcrypt.*` — system entries are symlinks into this partition.
- **Audio:** `audio.primary.mpq8064.so` + policy HALs, QDSP6-related
  libs (22 audio rows), `wcd9310` firmware (population on bueller
  hardware still *Unknown* — no analog jack).
- **Modules:** stock `.ko` set — `ath6kl_usb.ko` (via `wlan.ko` symlink
  → `ath6kl-3.5/ath6kl_usb.ko`), `alx.ko`, `ozwpan.ko`,
  `radio-iris-transport.ko`, `adsprpc.ko`, crypto modules.
- **Daemons:** `btremoted`, `qseecomd`, `thermald`, `thermal-engine`,
  `mpdecision`, `time_daemon`, `sensors.qcom`, `subsystem_ramdump`.

## Licensing — the honest part

No per-component license files were located beside these files in the
image, so every row is `license_status=unknown` with redistribution
"unknown — treat as proprietary". That is a *policy* stance, not a legal
determination per file: Amazon/Qualcomm/Atheros components in stock
images are conventionally proprietary and non-redistributable; AOSP
components (excluded from this manifest scope) are Apache-2.0. Future
HellFireOS builds must follow the extract-locally model (user provides
stock files; project distributes tooling only). Verified exceptions
that exist upstream in linux-firmware are listed below — they are
redistributable under vendor licences, **not** open source.

## Upstream-available exceptions (verified 2026-12-28)

Cross-check against `linux-firmware` (`git.kernel.org`, `WHENCE`
licence records, file fetches). "Upstream-available" ≠ open source:
all of these remain **proprietary binary blobs** under vendor
redistribution licences — redistributable in binary form under stated
conditions, not modifiable, not OSI-open.

| Stock component(s) | Upstream linux-firmware path | Match / availability | Licence (WHENCE / SPDX) | Redistribution terms (summary) |
| --- | --- | --- | --- | --- |
| `/system/etc/firmware/a300_pfp.fw`, `a300_pm4.fw` (Adreno 320 — the GPU this device needs) | `qcom/a300_pfp.fw`, `qcom/a300_pm4.fw` | **Byte-identical** (SHA-256 verified against upstream files) | `LicenseRef-LICENSE.qcom` — "Redistributable. See LICENSE.qcom and NOTICE.qcom" | Binary redistribution permitted; conditions include Qualcomm-platform restriction, inclusion of licence text, no QTI marks, keep notices. Not source-available. |
| `/system/etc/firmware/a225_*`, `leia_*` (other Adreno gens, **not needed** for A300) | `qcom/a225_*`, `qcom/leia_*` | Present upstream (same family licence) | `LicenseRef-LICENSE.qcom` | Same as above. |
| `/system/etc/firmware/ar3k/1020201/{PS_ASIC.pst,RamPatch.txt}` (AR3K Bluetooth) | `ar3k/1020201/PS_ASIC.pst`, `ar3k/1020201/RamPatch.txt` | Present upstream (HTTP 200) | `LICENCE.atheros-firmware` — BSD-3-Clause-style + limited patent clause | Binary redistribution permitted with copyright/notice retention; no reverse engineering. |
| `ath6k/AR6004/hw1.2/{bdata.bin,fw-2.bin}`, `hw1.3/{bdata.bin,fw-3.bin}` | `ath6k/AR6004/hw1.2/*`, `hw1.3/*` | Present upstream under `LICENCE.atheros-firmware` — **but different naming** than stock (`fw-2/fw-3.bin` vs `fw.ram.bin`, `bdata.bin` vs `bdata.bin_usb/_sdio`) | `LICENCE.atheros-firmware` | Same Atheros terms. |
| `ath6k/AR6004/hw3.0/*` (**the only regular AR6004 payload in stock**) | — | **Absent upstream** | n/a | Stock files remain proprietary; hw3.0-vs-hw1.3 compatibility with mainline `ath6kl` is **open**. |

Practical consequence: for HellFireCFW (mainline Linux on the Qualcomm
APQ8064) the GPU firmware (`a300_*`) and the AR3K Bluetooth firmware are
obtainable from linux-firmware without extracting them from the stock
image — subject to the licence conditions above. Everything else in this
manifest stays on the extract-locally model. ath6kl Wi-Fi firmware
remains the least certain component (hw3.0 gap above).

## Method & limits

Extracted via 7z from the block-OTA-reconstructed system image plus the
modem FAT image; ELF class/machine parsed from headers; version hints
by string search (sparse — most rows empty); subsystem/needed-by are
documented heuristics, not verified dependency analysis. DT_NEEDED-level
dependency closure was not computed in this phase.

Companion: [firmware inventory](firmware-5.2.7.4-inventory.md),
[hardware support](bueller-hardware-support.md).
