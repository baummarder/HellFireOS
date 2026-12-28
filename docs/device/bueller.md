# Amazon Fire TV (1st Generation) — `bueller`

Technical profile of the HellFireOS target device. Values are included only with a source;
everything else is marked **Not documented yet**, never estimated. Where sources disagree, the
disagreement is stated.

## Identity

| Property | Value | Evidence |
| --- | --- | --- |
| Product | Amazon Fire TV, 1st generation (2014 tabletop box) | Verified — Wikipedia, citing Amazon launch reporting |
| Codename | `bueller` (after Ferris Bueller from *Ferris Bueller's Day Off*) | Verified — Wikipedia |
| Model (reported) | `CL1130`; `ro.product.model` = `AFTB`, `ro.product.device` = `bueller` | Verified — toolkit README (model `CL1130`, `AFTB`, codename `bueller`); `ro.product.device` Reported — toolkit tested unit |
| Model identifier | `AFTB` (Fire TV 1st Gen, 2014) | Verified — Amazon Developer, Fire OS overview |
| Announced / released | 12 April 2014 (US), US$99 | Verified — Wikipedia |

## Hardware specifications

| Component | Specification | Evidence |
| --- | --- | --- |
| SoC | Qualcomm Snapdragon 600, APQ8064T | Verified — Wikipedia infobox, citing published specifications |
| CPU | Qualcomm Krait 300, quad-core, up to 1.7 GHz, 32-bit ARMv7 | Verified — Wikipedia; architecture also stated in the toolkit README |
| GPU | Qualcomm Adreno 320 | Verified — Wikipedia |
| RAM | 2 GB | Verified — Amazon Help, "Which Fire TV Device Do I Have?" (2 GB memory). Earlier entry: LPDDR2 type from Wikipedia (Verified). |
| Storage | 8 GB internal, about 4.5 GB available to the user | Verified — Amazon Help, "Which Fire TV Device Do I Have?" |
| Video output | HDMI, up to 1080p | Verified — Wikipedia |
| Audio | Dolby Digital Plus 7.1 pass-through | Verified — Wikipedia |
| Networking | 10/100 Ethernet; dual-band Wi-Fi 802.11a/b/g/n/ac (2×2 MIMO) | Verified — Wikipedia. Note: one Wikipedia mirror describes the Wi-Fi as 802.11a/b/g/n; the 802.11ac entry is kept from the earlier Wikipedia reading and is **not re-confirmed**. |
| Wireless | **Bluetooth version conflicting:** 4.0 (earlier Wikipedia reading, remote with microphone for voice search) vs. **3.0** (Wikipedia mirror text) | Conflicting — **not resolved**. Check the current Wikipedia page or Amazon documentation before relying on either version. |
| HDMI-CEC | Basic CEC support, with reported working keys: Up, Down, Left, Right, Select, Play, Pause (depending on the TV brand) | Reported — Kodi wiki FireTV hardware page (community notes). Not confirmed by Amazon. |
| Ports | HDMI, USB 2.0, Ethernet, power (6.25 V, 2.5 A adapter) | Verified — Wikipedia |
| Dimensions / weight | 115 × 115 × 17.5 mm, 281 g | Verified — Wikipedia |

## Software background

- The device shipped with Amazon's Fire OS (press figures list Fire OS 5 "Bellini" for the
  original model line; units were updated over time). **Verified** — Wikipedia.
- Amazon's developer documentation lists Fire TV 1st Gen (`AFTB`) at Android API level 22
  (Android 5.1) on Fire OS 5. **Verified** — Amazon Developer, Fire OS overview.
- The latest official software for Fire TV 1st Generation is reported as **Fire OS
  5.2.7.4 (Android 5.1.1, API 22, build `656639420`)**. **Reported** — toolkit compatibility
  notes quote Amazon's software-update table; the tested unit ran exactly this build. The toolkit
  README confirms that the tested firmware is Fire OS 5.2.7.4 / Android 5.1.1. **Verified** for
  that README statement.
- This is a **pre-Treble** Android device: generic system images are not applicable.
  The Android API level is **Verified** (Amazon Developer). The toolkit README states that there
  is no official LineageOS Bueller build. **Verified** (README statement); the consequence for
  generic images is **Reported**.
- Fire OS 5.x builds for the 51.1.4.0 line exist in two variants that differ in build string:
  `51.1.4.0_user_514006420` and `51.1.4.0_user_514005520`. AFTVnews reporting from 2014 describes
  the `514005520` build as not XBMC-compatible and recommends updating it to `514006420`.
  **Reported** — AFTVnews forum reporting; the two strings are distinct builds, not a typo.

## Boot, firmware, and recovery — what is known

- The boot chain is historically locked; public unlock work targeted old bootloader
  generations. **Reported** — toolkit compatibility notes.
- Community reports indicate that stock 51.1.4.1 and newer permanently block a downgrade by
  programming an eFuse. **Reported** — AFTVnews and SlashGear reporting from 2015 and XDA threads.
  No Amazon or primary hardware source was found in this research pass. See
  [boot process research](../research/boot-process.md).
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
  temporary-root working method on Fire OS 5.2.7.4. The toolkit README confirms the workflow and its
  boundaries. **Verified** for the README statements; the exploit details are **Reported**.
  See [Stock Fire OS guide](../guides/stock-fire-os.md) for an original, attributed summary.
- Historical prerooted stock images and TWRP recovery existed for early Fire OS 5 units
  (2016-era XDA/AFTVnews reporting). That path depends on old software versions and is
  **not** evidence that current units can be unlocked.
- postmarketOS maintains community notes for this hardware
  ([Amazon Fire TV (amazon-bueller)](https://wiki.postmarketos.org/wiki/Amazon_Fire_TV_%28amazon-bueller%29)).
  The postmarketOS device category lists `amazon-bueller` with Snapdragon 600 (APQ8064), armv7,
  2014, and the column **"Booting" marked "No"**. **Verified** — postmarketOS category page:
  postmarketOS does not boot on this device. This is a research lead for kernel work, not a
  compatibility claim.
- A freedreno community wiki page for Fire TV references a `firetv-drm` kernel branch and a
  `bueller` defconfig. **Reported**, from an old wiki page; not verified against a current tree.

## Sources

- Wikipedia, *Amazon Fire TV* (specifications and first-generation sections; current page should be
  rechecked for the Bluetooth version):
  <https://en.wikipedia.org/wiki/Amazon_Fire_TV>
- Amazon Developer, Fire OS overview (device models, API levels, Fire OS versions):
  <https://developer.amazon.com/docs/fire-tv/fire-os-overview.html>
- Amazon Help, "Which Fire TV Device Do I Have?" (storage, memory, device listing):
  <https://digprjsurvey.amazon.co.uk/csad/help/node/201640900>
- Fire TV Bueller Toolkit README (model identifiers, tested firmware, boundaries, LineageOS statement):
  <https://github.com/Delitants/firetv-bueller-toolkit/blob/main/README.md>
- Fire TV Bueller Toolkit — repository (compatibility notes file not located in this research pass):
  <https://github.com/Delitants/firetv-bueller-toolkit>
- XDA reference thread for temporary root/debloat on Fire OS 5.2.7.4 (read online; see the
  stock guide for access notes):
  <https://xdaforums.com/t/root-guide-aftb-bueller-fire-os-5-2-7-4-temp-root-debloat-projectivy-and-aurora.4801644/>
- Kodi wiki, FireTV hardware (community notes on CEC):
  <https://Kodi.wiki/view/FireTV_Hardware>
- AFTVnews, 51.1.4.0 build variants (2014):
  <https://www.aftvnews.com/?p=2567>
- postmarketOS device category (Amazon), column "Booting":
  <https://wiki.postmarketos.org/wiki/Category:Amazon>
- freedreno community wiki, Fire TV page (old, unverified lead):
  <https://github.com/freedreno/freedreno/wiki/FireTV>
