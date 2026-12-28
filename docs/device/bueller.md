# Amazon Fire TV (1st Generation) — `bueller`

Technical profile of the HellFireOS target device. Values are included only with a source;
everything else is marked **Not documented yet**, never estimated.

## Identity

| Property | Value | Evidence |
| --- | --- | --- |
| Product | Amazon Fire TV, 1st generation (2014 tabletop box) | Verified — Wikipedia, citing Amazon launch reporting |
| Codename | `bueller` (after Ferris Bueller from *Ferris Bueller's Day Off*) | Verified — Wikipedia |
| Model (reported) | `CL1130`; `ro.product.model` = `AFTB`, `ro.product.device` = `bueller` | Reported — Fire TV Bueller Toolkit tested unit; `AFTB` also verified below |
| Model identifier | `AFTB` (Fire TV 1st Gen, 2014) | Verified — Amazon Developer, Fire OS overview |
| Announced / released | 12 April 2014 (US), US$99 | Verified — Wikipedia |

## Hardware specifications

| Component | Specification | Evidence |
| --- | --- | --- |
| SoC | Qualcomm Snapdragon 600, APQ8064T | Verified — Wikipedia infobox, citing published specifications |
| CPU | Qualcomm Krait 300, quad-core, up to 1.7 GHz, 32-bit ARMv7 | Verified — Wikipedia; architecture reported by toolkit compatibility notes |
| GPU | Qualcomm Adreno 320 | Verified — Wikipedia |
| RAM | 2 GB LPDDR2 | Verified — Wikipedia |
| Storage | 8 GB internal | Verified — Wikipedia |
| Video output | HDMI, up to 1080p | Verified — Wikipedia |
| Audio | Dolby Digital Plus 7.1 pass-through | Verified — Wikipedia |
| Networking | 10/100 Ethernet; dual-band Wi-Fi 802.11a/b/g/n/ac (2×2 MIMO) | Verified — Wikipedia |
| Wireless | Bluetooth 4.0 (remote with microphone for voice search) | Verified — Wikipedia |
| Ports | HDMI, USB 2.0, Ethernet, power (6.25 V, 2.5 A adapter) | Verified — Wikipedia |
| Dimensions / weight | 115 × 115 × 17.5 mm, 281 g | Verified — Wikipedia |

## Software background

- The device shipped with Amazon's Fire OS (press figures list Fire OS 5 "Bellini" for the
  original model line; units were updated over time). **Verified** — Wikipedia.
- Amazon's developer documentation lists Fire TV 1st Gen (`AFTB`) at Android API level 22
  (Android 5.1) on Fire OS 5. **Verified** — Amazon Developer, Fire OS overview.
- The latest official software for Fire TV 1st Generation is reported as **Fire OS
  5.2.7.4 (Android 5.1.1, API 22, build `656639420`)**. **Reported** — toolkit compatibility
  notes quote Amazon's software-update table; the tested unit ran exactly this build.
- This is a **pre-Treble** Android device: generic system images are not applicable.
  The Android API level is **Verified** (Amazon Developer); the consequence for generic images
  is **Reported** — toolkit compatibility notes.

## Boot, firmware, and recovery — what is known

- The boot chain is historically locked; public unlock work targeted old bootloader
  generations. **Reported** — toolkit compatibility notes.
- Reports indicate Amazon's 51.1.4.1 update permanently closed a downgrade route by
  programming an eFuse. **Reported, unverified by HellFireOS** — no primary source has been
  checked yet; see [boot process research](../research/boot-process.md).
- No usable fastboot or EDL flashing interface was established on the toolkit's tested
  unit (`adb reboot edl` only returned to normal Lab126 USB ADB). **Reported**.
- eMMC hardware access has been documented by hardware hackers, but it is invasive and
  does not by itself create a compatible ROM or undo a fused bootloader policy.
  **Reported** — see Sources.
- Exact partition layout, signing details, and per-unit bootloader versions:
  **Not documented yet** — open research questions.

## Community research around this device

- XDA-hosted temporary-root/debloat guides and the companion
  [Fire TV Bueller Toolkit](https://github.com/Delitants/firetv-bueller-toolkit) document a
  temporary-root working method on Fire OS 5.2.7.4. See
  [Stock Fire OS guide](../guides/stock-fire-os.md) for an original, attributed summary.
- Historical prerooted stock images and TWRP recovery existed for early Fire OS 5 units
  (2016-era XDA/AFTVnews reporting). That path depends on old software versions and is
  **not** evidence that current units can be unlocked.
- postmarketOS maintains community notes for this hardware
  ([Amazon Fire TV (amazon-bueller)](https://wiki.postmarketos.org/wiki/Amazon_Fire_TV_%28amazon-bueller%29)).
  The postmarketOS device list places `amazon-bueller` on Snapdragon 600 (APQ8064), armv7, 2014,
  with a status column marked "No" whose meaning is not confirmed. **Unverified by HellFireOS** —
  a research lead, not an endorsement of compatibility.

## Sources

- Wikipedia, *Amazon Fire TV* (specifications and first-generation sections):
  <https://en.wikipedia.org/wiki/Amazon_Fire_TV>
- Amazon Developer, Fire OS overview (device models, API levels, Fire OS versions):
  <https://developer.amazon.com/docs/fire-tv/fire-os-overview.html>
- Fire TV Bueller Toolkit — device identifiers, tested build, and compatibility conclusions:
  <https://github.com/Delitants/firetv-bueller-toolkit> and
  <https://github.com/Delitants/firetv-bueller-toolkit/blob/main/docs/compatibility.md>
- XDA reference thread for temporary root/debloat on Fire OS 5.2.7.4 (read online; see the
  stock guide for access notes):
  <https://xdaforums.com/t/root-guide-aftb-bueller-fire-os-5-2-7-4-temp-root-debloat-projectivy-and-aurora.4801644/>
- postmarketOS device category (Amazon):
  <https://wiki.postmarketos.org/wiki/Category:Amazon>
