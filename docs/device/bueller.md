# Amazon Fire TV (1st Generation) — `bueller`

Technical profile of the HellFireOS target device. Values are included only with a source;
everything else is marked **Not documented yet**, never estimated. Where sources disagree, the
disagreement is stated.

## Identity

| Property | Value | Evidence |
| --- | --- | --- |
| Product | Amazon Fire TV, 1st generation (2014 tabletop box) | Verified — Wikipedia (EN, DE), citing Amazon launch reporting |
| Codename | `bueller` (after Ferris Bueller from *Ferris Bueller's Day Off*) | Verified — Wikipedia (EN, DE) |
| Model | `CL1130` (box); `AFTB` (Android model identifier) | Verified — TechInfoDepot device table (`CL1130`), toolkit README (`CL1130`, `AFTB`, `bueller`); `AFTB` also verified by Amazon Developer Fire OS overview |
| Announced / released | 12 April 2014 (US), US$99 | Verified — Wikipedia (EN, DE) |

## Hardware specifications

| Component | Specification | Evidence |
| --- | --- | --- |
<<<<<<< Updated upstream
| SoC | Qualcomm Snapdragon 600, APQ8064T | Verified — Wikipedia (EN, DE), TechInfoDepot |
| CPU | Qualcomm Krait 300, quad-core, up to 1.7 GHz, 32-bit ARMv7 | Verified — Wikipedia (EN); architecture also stated in the toolkit README |
| GPU | Qualcomm Adreno 320 | Verified — Wikipedia (EN) |
| RAM | 2 GB LPDDR2 | Verified — Wikipedia (EN, device section); Amazon Help ("Which Fire TV Device Do I Have?", 2 GB memory) |
| Storage | 8 GB internal, about 4.5 GB available to the user | Verified — Amazon Help, "Which Fire TV Device Do I Have?" |
| Video output | HDMI, up to 1080p | Verified — Wikipedia (EN, DE) |
| Audio | Dolby Digital Plus 7.1 pass-through | Verified — Wikipedia (EN, DE) |
| Networking | 10/100 Ethernet; dual-band Wi-Fi with 2×2 MIMO | Verified — Wikipedia (EN). 802.11ac is **not re-confirmed**; an older Wikipedia reading listed it, while one mirror lists 802.11a/b/g/n only. |
| Bluetooth | **Bluetooth 4.0 (HID, SPP)** according to the current German Wikipedia page, and the MGWiki mirror. **Bluetooth 3.0 (HID, SPP)** according to the TechInfoDepot device table for model CL1130. | **Conflicting**, partly resolved: 4.0 is supported by the most recent German Wikipedia revision, 3.0 by a model-specific device table. Not resolved against Amazon's own 2014 spec page (not found). |
| Remote | Bluetooth remote with microphone for voice search | Verified — Wikipedia (EN) |
=======
| SoC | Qualcomm Snapdragon 600, APQ8064T | Verified — Wikipedia infobox, citing published specifications |
| CPU | Qualcomm Krait 300, quad-core, up to 1.7 GHz, 32-bit ARMv7 | Verified — Wikipedia; architecture also stated in the toolkit README |
| GPU | Qualcomm Adreno 320 | Verified — Wikipedia |
| RAM | 2 GB LPDDR2 (Samsung `K3PE0E00QM-CGC2` in teardown unit) | Verified — Amazon Help for capacity; Wikipedia for LPDDR2. Part number: Reported — iFixit teardown (single unit). |
| Storage | 8 GB internal, about 4.5 GB available to the user (Toshiba `THGBM5G6A2JBAIR` eMMC in teardown unit) | Capacity Verified — Amazon Help. Part number: Reported — iFixit teardown / FCC-derived listings. |
| Video output | HDMI, up to 1080p | Verified — Wikipedia |
| Audio | Dolby Digital Plus 7.1 pass-through; optical TOSLINK out (TI `DIT4192` transmitter in teardown unit) | Verified — Wikipedia for DD+; TOSLINK/chip Reported — iFixit teardown |
| Networking | 10/100 Ethernet (Atheros `AR8152-B` PCIe controller in teardown unit); dual-band Wi-Fi 802.11a/b/g/n, 2×2 MIMO — **no 802.11ac** (Qualcomm Atheros `QCA6234XH` module: AR6004 Wi-Fi over USB + AR3002 Bluetooth) | Ethernet: Verified — Wikipedia for 10/100; chip Reported — iFixit teardown / FCC-derived DeviWiki (FCC IDs `S59-4891`, `PPD-QCA6234`). Wi-Fi: **Resolved 2026-12-28** — convergent FCC-derived + teardown + stock-image evidence (`ath6kl_usb`, `qca6234-service`); see [development status](../research/DEVELOPMENT_STATUS.md). The earlier "ac" claim conflated 2nd-generation specs. |
| Wireless | Bluetooth **4.0** (remote `CC2560` in teardown unit is dual-mode Classic/LE) | Reported — convergent: iFixit teardown spec list, FCC-derived DeviWiki flags, Amazon specification table reproduced there, and current Wikipedia infobox. An older mirror text saying 3.0 is treated as superseded (likely Stick confusion), but no primary FCC exhibit has been read directly yet. |
>>>>>>> Stashed changes
| HDMI-CEC | Basic CEC support, with reported working keys: Up, Down, Left, Right, Select, Play, Pause (depending on the TV brand) | Reported — Kodi wiki FireTV hardware page (community notes). Not confirmed by Amazon. |
| Ports | HDMI, USB 2.0, Ethernet, power (6.25 V, 2.5 A adapter) | Verified — Wikipedia (EN, DE) |
| Dimensions / weight | 115 × 115 × 17.5 mm, 281 g | Verified — Wikipedia (EN) |

## Software background

<<<<<<< Updated upstream
- The device shipped with Amazon's Fire OS 5 "Bellini". **Verified** — Wikipedia (EN, DE).
=======
- As shipped, the first generation ran **Fire OS 3.0 / Android 4.2 (API 17)** per Amazon's
  specification table (reproduced by DeviWiki); Wikipedia's infobox instead lists Fire OS 5
  "Bellini" as "Original" for the aggregated product line. Units were updated over time to
  Fire OS 5. **Reported** — DeviWiki/Amazon table vs. Wikipedia infobox aggregation.
>>>>>>> Stashed changes
- Amazon's developer documentation lists Fire TV 1st Gen (`AFTB`) at Android API level 22
  (Android 5.1) on Fire OS 5. **Verified** — Amazon Developer, Fire OS overview.
- The latest system version for Fire TV 1st Generation is **Fire OS 5.2.7.4** according to German
  Wikipedia. The toolkit README confirms the tested firmware is Fire OS 5.2.7.4 / Android 5.1.1.
  **Verified** for these statements. The build number `656639420` is **Reported** from toolkit
  compatibility notes.
- This is a **pre-Treble** Android device: generic system images are not applicable. The Android API
  level is **Verified** (Amazon Developer). The toolkit README states that there is no official LineageOS
  Bueller build. **Verified** (README statement); the consequence for generic images is **Reported**.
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
- A 2014 GPT partition table (20 partitions from `sbl1` to `userdata`) is
  *Reported* from a single 2014 unit (freedreno wiki). Whether it holds on
  Fire OS 5.2.7.4 units or other revisions is **Unknown**.
- Exact partition layout on 5.2.7.4 units/revisions, signing details, and
  per-unit bootloader versions: **Not documented yet** — open research questions.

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
- A freedreno community wiki page for Fire TV (edited 2014) references a `firetv-drm` kernel
  branch and `bueller_rob_defconfig`. **Audit-verified reachable 2026-12-28**; the branch
  Makefile identifies Linux 3.4.0. Completeness/applicability unverified.

## Sources

- Wikipedia, *Amazon Fire TV* (EN; specifications and first-generation sections):
  <https://en.wikipedia.org/wiki/Amazon_Fire_TV>
- Wikipedia, *Amazon Fire TV* (DE; current model overview, Bluetooth 4.0 for 1st generation, system version 5.2.7.4):
  <https://de.wikipedia.org/wiki/Amazon_Fire_TV>
- TechInfoDepot, *Amazon Fire TV Devices* (model CL1130, Bluetooth 3.0 entry):
  <https://techinfodepot.shoutwiki.com/wiki/Amazon_Fire_TV_Devices>
- Amazon Developer, Fire OS overview (device models, API levels, Fire OS versions):
  <https://developer.amazon.com/docs/fire-tv/fire-os-overview.html>
- Amazon Help, "Which Fire TV Device Do I Have?" (storage, memory, device listing):
  <https://digprjsurvey.amazon.co.uk/csad/help/node/201640900>
- Fire TV Bueller Toolkit README (model identifiers, tested firmware, boundaries, LineageOS statement):
  <https://github.com/Delitants/firetv-bueller-toolkit/blob/main/README.md>
- Fire TV Bueller Toolkit — compatibility notes (`docs/compatibility.md`; located and read in
  the 2026-12-28 audit, claims remain *Reported*):
  <https://github.com/Delitants/firetv-bueller-toolkit/blob/main/docs/compatibility.md>
- XDA reference thread for temporary root/debloat on Fire OS 5.2.7.4 (read online; see the
  stock guide for access notes):
  <https://xdaforums.com/t/root-guide-aftb-bueller-fire-os-5-2-7-4-temp-root-debloat-projectivy-and-aurora.4801644/>
- Kodi wiki, FireTV hardware (community notes on CEC):
  <https://Kodi.wiki/view/FireTV_Hardware>
- AFTVnews, 51.1.4.0 build variants (2014):
  <https://www.aftvnews.com/?p=2567>
- iFixit, *Amazon Fire TV Teardown* (chip identifications, ports, Bluetooth 4.0, 802.11a/b/g/n):
  <https://www.ifixit.com/Teardown/Amazon+Fire+TV+Teardown/23856>
- DeviWiki (ex WikiDevi), *Amazon Fire TV (CL1130)* (FCC-derived chips: QCA6234/AR6004/AR3002,
  AR8152-B, Toshiba eMMC, Samsung RAM; FCC IDs `S59-4891`, `PPD-QCA6234`):
  <https://deviwiki.com/wiki/Amazon_Fire_TV_(CL1130)>
- postmarketOS device category (Amazon), column "Booting":
  <https://wiki.postmarketos.org/wiki/Category:Amazon>
- freedreno community wiki, Fire TV page (old, unverified lead):
  <https://github.com/freedreno/freedreno/wiki/FireTV>
