# Hardware Research Notes — `bueller`

What is known about the hardware HellFireOS must eventually support, and what is not.

## Confirmed starting point

The device profile in [docs/device/bueller.md](../device/bueller.md) lists the verified
baseline: Qualcomm APQ8064T (Snapdragon 600), Krait 300 quad-core at up to 1.7 GHz (32-bit
ARMv7), Adreno 320 GPU, 2 GB LPDDR2 RAM, 8 GB internal storage, HDMI/USB 2.0/Ethernet,
Bluetooth 4.0, and dual-band Wi-Fi. Sources are linked there; this file does not duplicate
them.

## Why the hardware matters for an alternative OS

- **32-bit ARMv7 platform.** Modern upstream kernels and Android builds increasingly target
  64-bit. Any HellFireOS kernel work must reckon with ARMv7 support status in current
  Linux/Android trees. *Research question — not yet investigated.*
- **Adreno 320 graphics.** Usable GPU support depends on driver availability for this
  generation (for example freedreno/Mesa coverage for Adreno 3xx). *Research question.*
- **Pre-Treble Android base.** Fire OS 5.2.7.4 is Android 5.1.1 (API 22). There is no
  Treble vendor split and no official LineageOS `bueller` build (reported by the toolkit's
  compatibility notes), so "just flash a generic image" is not an option. *Reported.*
- **Remote input.** The stock remote pairs over Bluetooth 4.0; input handling for an
  alternative system must be investigated. *Research question.*

## Unknowns to resolve before any boot experiments

- Board revisions and their differences across production runs.
- eMMC part/vendor and health-assessment options for decade-old units.
- Exact partition layout, firmware versions per bootloader generation, and rollback state.
- Which peripherals (HDMI-CEC, USB devices, game controllers) the stock kernel exposes,
  as a baseline for driver work.
- Whether any upstream or community kernel tree already carries APQ8064 Fire TV support
  worth building on (postmarketOS device notes are a lead to evaluate, not a result).

## Method rule

No value enters this repository's documentation without a source. Estimates from teardown
blogs or forum posts are labelled *Reported* until checked against hardware or primary
documentation.
