# Hardware Research Notes — `bueller`

What is known about the hardware HellFireOS must eventually support, and what is not.

## Confirmed starting point

The device profile in [docs/device/bueller.md](../device/bueller.md) lists the verified
baseline: Qualcomm APQ8064T (Snapdragon 600), Krait 300 quad-core at up to 1.7 GHz (32-bit
ARMv7), Adreno 320 GPU, 2 GB RAM, 8 GB internal storage (about 4.5 GB available to the user), HDMI/USB 2.0/Ethernet,
and dual-band Wi-Fi. The Bluetooth version is **conflicting** between sources (3.0 or 4.0) and is not
resolved here. Sources are linked in the device profile.

## Why the hardware matters for an alternative OS

- **32-bit ARMv7 platform.** Modern upstream kernels and Android builds increasingly target
  64-bit. The APQ8064 SoC is still present in mainline Linux as an ARMv7 device tree
  (`arch/arm/boot/dts/qcom-apq8064.dtsi`), so a mainline-based kernel is not ruled out by the
  SoC alone. *Reported — from kernel patch threads; boot on real hardware not verified.*
- **Adreno 320 graphics (partially answered).**
  - Adreno 320 is an A3xx-generation GPU, used in APQ8064 / Snapdragon S4 Pro parts.
    *Verified — Wikipedia, Adreno table.*
  - The open reverse-engineered stack (Freedreno) targets the A2xx and A3xx families, with a
    Gallium3D driver in mainline Mesa and the MSM DRM driver in mainline Linux. *Reported —
    Phoronix / X.Org release coverage (older articles; current state not re-verified).*
  - Linux firmware ships A3xx firmware files for the mainline MSM driver. *Verified — linux-firmware
    commit "qcom: add firmware files for Adreno A3xx".*
  - MSM DRM gained DSI support for MSM8960 and APQ8064 hardware. *Reported — Phoronix,
    Linux 4.5 coverage.*
  - Still open: whether display, GPU acceleration and DSI/HDMI paths work together on this exact
    board under a mainline kernel. *Unknown.*
- **Pre-Treble Android base.** Fire OS 5.2.7.4 is Android 5.1.1 (API 22). Amazon's developer
  documentation lists the 1st Gen Fire TV (model `AFTB`) at Android API level 22 / Fire OS 5.
  *Verified — Amazon Developer, Fire OS overview.* The toolkit README states that there is no
  official LineageOS Bueller build, so "just flash a generic image" is not an option.
  *Verified (Android level and README statement).*
- **Remote input.** The stock remote pairs over Bluetooth; the exact version is conflicting (3.0 or 4.0,
  see device profile). Community notes report basic HDMI-CEC key support (Up, Down, Left, Right, Select,
  Play, Pause) that depends on the TV brand. *Reported — Kodi wiki FireTV hardware page.* Input
  handling for an alternative system is still a research question.

## Unknowns to resolve before any boot experiments

- Board revisions and their differences across production runs. No hardware-revision source was
  found in this research pass.
- eMMC part/vendor and health-assessment options for decade-old units.
- Exact partition layout, firmware versions per bootloader generation, and rollback state.
- Which peripherals (USB devices, game controllers) the stock kernel exposes, as a baseline for driver
  work. HDMI-CEC behaviour is only community-reported so far.
- Bluetooth version on the device (3.0 vs. 4.0): conflicting sources, unresolved.
- Whether a mainline or community kernel tree boots on this exact board. The postmarketOS
  device category lists `amazon-bueller` with the column **"Booting" marked "No"**
  (**Verified**: postmarketOS does not boot on this device yet). Community wiki notes reference a
  `firetv-drm` kernel branch, which is unverified. *Open lead.*

## Method rule

No value enters this repository's documentation without a source. Estimates from teardown
blogs or forum posts are labelled *Reported* until checked against hardware or primary
documentation.
