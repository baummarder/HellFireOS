# Hardware Research Notes — `bueller`

What is known about the hardware HellFireOS must eventually support, and what is not.

## Confirmed starting point

The device profile in [docs/device/bueller.md](../device/bueller.md) lists the verified
baseline: Qualcomm APQ8064T (Snapdragon 600), Krait 300 quad-core at up to 1.7 GHz (32-bit
ARMv7), Adreno 320 GPU, 2 GB RAM, 8 GB internal storage (about 4.5 GB available to the user), HDMI/USB 2.0/Ethernet,
and dual-band Wi-Fi (802.11a/b/g/n 2×2, no 802.11ac — resolved 2026-12-28, see
[device profile](../device/bueller.md)). Bluetooth is **4.0** on convergent FCC-derived/
teardown evidence (QCA6234XH module, AR3002). Sources are linked in the device profile.

## Why the hardware matters for an alternative OS

- **32-bit ARMv7 platform.** Modern upstream kernels and Android builds increasingly target
  64-bit. The APQ8064 SoC is still present in mainline Linux as an ARMv7 device tree
  (`arch/arm/boot/dts/qcom/qcom-apq8064.dtsi` in v6.6; older path
  `arch/arm/boot/dts/qcom-apq8064.dtsi` in v5.15 — both Audit-verified 2026-12-28). The
  v6.6 DTSI defines an `adreno-320.2` GPU node, HDMI-TX, DSI controllers, PM8921, USB and
  SDCC nodes, all disabled pending a board file. Mainline v6.6 board files exist for
  APQ8064 asus-nexus7-flo, cm-qs600, ifc6410 and sony-yuga — **no `bueller` board DTS**.
  So a mainline-based kernel is not ruled out by the SoC alone, but SoC support is not
  board boot. *Boot on this board: Unknown.*
- **Adreno 320 graphics (partially answered).**
  - Adreno 320 is an A3xx-generation GPU, used in APQ8064 / Snapdragon S4 Pro parts.
    *Verified — Wikipedia, Adreno table.*
  - Mesa's current Freedreno documentation states the GLES/GL driver covers Adreno 2xx–6xx,
    while the Vulkan Turnip driver is 6xx-only with no plans for a5xx or earlier — so the
    Adreno 320 path is Freedreno GLES plus the mainline MSM DRM kernel driver.
    *Verified — Mesa documentation, Audit-read 2026-12-28.*
  - linux-firmware ships `qcom/a300_pfp.fw` and `qcom/a300_pm4.fw` (presence Audit-verified
    2026-12-28) and no `a320_pfp.fw` (404). Which firmware file(s) the `adreno-320.2` in the
    mainline DTSI actually requests is *Unknown* — to be settled from MSM driver source.
  - MSM DRM gained DSI support for MSM8960 and APQ8064 hardware. *Reported — Phoronix,
    Linux 4.5 coverage.*
  - Still open: whether display, GPU acceleration and DSI/HDMI paths work together on this exact
    board under a mainline kernel. *Unknown.*
- **Pre-Treble Android base.** Fire OS 5.2.7.4 is Android 5.1.1 (API 22). Amazon's developer
  documentation lists the 1st Gen Fire TV (model `AFTB`) at Android API level 22 / Fire OS 5.
  *Verified — Amazon Developer, Fire OS overview.* The toolkit README states that there is no
  official LineageOS Bueller build, so "just flash a generic image" is not an option.
  *Verified (Android level and README statement).*
- **Remote input.** The stock remote pairs over Bluetooth 4.0 (TI CC2560 in the remote, per
  teardown; see device profile). Community notes report basic HDMI-CEC key support (Up, Down, Left, Right, Select,
  Play, Pause) that depends on the TV brand. *Reported — Kodi wiki FireTV hardware page.* Input
  handling for an alternative system is still a research question.

## Unknowns to resolve before any boot experiments

- Board revisions and their differences across production runs. No hardware-revision source was
  found in this research pass.
- eMMC part is Toshiba `THGBM5G6A2JBAIR` in the teardown unit (*Reported* — iFixit/FCC-derived
  listings); fleet-wide part variation and health assessment for decade-old units remain open.
- Peripheral chips identified 2026-12-28 (teardown + FCC-derived listings, *Reported*):
  Wi-Fi/BT Qualcomm Atheros QCA6234XH (AR6004 USB Wi-Fi, 802.11a/b/g/n 2×2 dual-band + AR3002
  Bluetooth 4.0), Ethernet Atheros AR8152-B PCIe, audio TI DIT4192 TOSLINK transmitter,
  RAM Samsung `K3PE0E00QM-CGC2`. Board wiring/regulator details remain unknown.
- Partition layout on Fire OS 5.2.7.4 units/revisions (a 2014 single-unit GPT table is
  *Reported* — see [boot notes](boot-process.md)), firmware versions per bootloader
  generation, and rollback/fuse state.
- Which peripherals (USB devices, game controllers) the stock kernel exposes, as a baseline for driver
  work. HDMI-CEC behaviour is only community-reported so far.
- Bluetooth version resolved to 4.0 on convergent secondary evidence (see above); a direct
  FCC-exhibit read remains a confirmation nicety, not a blocker.
- Whether a mainline or community kernel tree boots on this exact board. The postmarketOS
  device category lists `amazon-bueller` with the column **"Booting" marked "No"** (*Verified
  in an earlier pass*; the wiki was bot-challenge-blocked in the 2026-12-28 audit, so this
  was not re-fetched there). postmarketOS (renamed Nura in 2026) removed its downstream
  APQ8064 fork kernel in November 2025 in favour of shared mainline kernels (*Verified —
  project blog, Audit-read*). The freedreno `firetv-drm` branch +
  `bueller_rob_defconfig` are reachable and identify as Linux 3.4.0 (*Audit-verified*);
  completeness unverified. *Open lead.*

## Method rule

No value enters this repository's documentation without a source. Estimates from teardown
blogs or forum posts are labelled *Reported* until checked against hardware or primary
documentation.
