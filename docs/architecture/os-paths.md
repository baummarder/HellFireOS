# OS Paths — Android-based, Mainline Linux, and Stock-based Options

This document compares the realistic ways a custom operating system could run on `bueller`. It
is a **decision aid, not an install guide**. No path below is ready for users, and none of them
is usable before the boot-process questions in [boot process research](../research/boot-process.md)
are answered from primary sources.

Evidence labels follow the [README](../../README.md): **Verified**, **Reported**, **Hypothesis**,
**Unknown**, **Planned**.

## Shared blockers (apply to every path)

1. **Boot chain.** Any custom kernel or system has to be started by the device's bootloader. The
   acceptance rules, signing, and the reported eFuse downgrade barrier are unresolved. *Reported*
   for the eFuse; *Unknown* for the acceptance rules.
2. **Kernel and device-tree source.** A usable kernel needs drivers for this board. No public
   device tree exists for `bueller` in mainline Linux. *Verified* by the absence of a `bueller` entry
   in the postmarketOS device category, which lists the device as not booting.
3. **Proprietary blobs.** Amazon's firmware, GPU/Wi-Fi/Bluetooth binaries and the Fire OS apps are
   proprietary. HellFireOS never redistributes them (see [third-party tools](../tools/third-party-tools.md)).
   Any path must either reuse blobs the user extracts from their own device or go without them.

## Option A — Android-based (AOSP 5.1.1 lineage)

- **Fit:** The device runs Fire OS 5, which is a fork of Android 5.1 (API 22). AOSP 5.1.1 source
  was published by Google (`5.1.1_r38`, final release line July 2016). *Verified* — Wikipedia, Android 5
  and Android Lollipop articles; Amazon Developer lists AFTB at Android API 22.
- **Reference devices with the same SoC:** The Google Nexus 4 (`mako`) and Nexus 7 (2013, `flo`/`deb`)
  use the APQ8064 SoC with an Adreno 320 GPU. LineageOS lists `mako` as a supported device with
  Qualcomm APQ8064. *Verified* — LineageOS wiki; postmarketOS SoC page.
- **Reported community history:** An LKML thread from 2016 calls the Nexus 7 among "the few Android
  devices that have a high degree of upstream support". The SoC is the same family, but the board
  differences are substantial.
- **Blockers specific to this path:** Android needs a device tree and vendor layer for this board,
  which do not exist publicly. The Fire OS 5 kernel source is needed as the reference. Amazon publishes
  a Fire TV source code notice page, but that page has historically been incomplete (AFTVnews, 2015).
  Whether the 1st-gen kernel source is listed there is **Unknown** in this research pass.
- **Status:** *Planned*, blocked by the shared blockers.

## Option B — Mainline Linux (postmarketOS-style)

- **Fit:** The postmarketOS SoC page lists APQ8064 as **Mainline: yes**, with Nexus 7 (2013, `flo`,
  testing), Nexus 4 (`mako`, archived) and HTC Droid DNA/Butterfly as devices. *Verified* — postmarketOS
  wiki.
- **Upstream progress:** A March 2025 patch series adds an initial device tree for the Nexus 4 with
  working regulators, eMMC and volume keys. *Reported* — LKML / patchwork threads.
- **Change in 2025:** postmarketOS removed its separate APQ8064 kernel in November 2025 in favour of
  linux-next, linux-stable and linux-lts. *Verified* — postmarketOS edge announcement. The consequence:
  this path now depends entirely on upstream kernel support, with no postmarketOS-maintained tree to fall
  back on.
- **Blockers specific to this path:** No upstream device tree for `bueller`. A custom device tree for
  the Fire TV would have to be written from hardware facts, which are still partly unknown (see
  [hardware notes](../research/hardware.md)). Display, GPU and remote input all need validation.
  Modem is not relevant on this device.
- **Status:** *Planned*, blocked by the shared blockers and the missing `bueller` device tree.

## Option C — Stock-based (Fire OS 5 userspace on the Amazon kernel)

- **Fit:** Keeps the Amazon kernel and boot chain. This is the most conservative option regarding
  hardware risk. The stock-based research so far (temporary root, debloating, launcher replacement) is
  documented in the [stock Fire OS guide](../guides/stock-fire-os.md).
- **Limits:** Improvements stay inside Amazon's kernel and security model. Temporary root depends on
  the stock Fire OS 5.2.7.4 build and does not persist across updates or reboots. *Reported* — toolkit
  README and compatibility notes.
- **Status:** *Investigated* for user-level changes. A replacement system on this path is *Hypothesis*.

## Not considered

- **Newer Fire OS (6, 7, 8) or Vega OS:** The 1st-gen device stops at Fire OS 5 (Amazon Developer). Newer
  Android-based Fire TV models use different SoCs and Android levels, so they are not comparable.
- **Generic Android TV images:** The device is pre-Treble and has no vendor split. Not applicable
  without a device-specific port. *Reported* — toolkit README (no official LineageOS build).

## Recommended research order

1. Answer the boot-process questions (partitions, acceptance rules, eFuse scope) from primary sources.
   This gates every option.
2. Check Amazon's Fire TV source code notice page for the 1st-gen kernel source (AFTB, Fire OS 5.2.7.4).
   Its completeness determines whether Option A or B can start at all.
3. Use the Nexus 4 / Nexus 7 device trees in upstream Linux and LineageOS as **reference** material for
   the APQ8064 port. Do not copy board-specific values without checking them against this device.
4. Only then decide between Option A (Android userspace, larger scope) and Option B (mainline Linux,
   smaller userspace, more kernel work).

## Sources

- Amazon Developer, Fire OS overview (AFTB, AFTM and other device/OS mappings):
  <https://developer.amazon.com/es/docs/fire-tv/fire-os-overview.html>
- Wikipedia, *Android Lollipop* (5.1.1 final release, AOSP availability, Fire OS 5 fork):
  <https://en.wikipedia.org/wiki/Android_Lollipop>
- LineageOS wiki, Google Nexus 4 (`mako`):
  <https://wiki.lineageos.org/devices/mako/>
- postmarketOS wiki, Qualcomm Snapdragon 600 (APQ8064):
  <https://wiki.postmarketos.org/wiki/Qualcomm_Snapdragon_600_(APQ8064)>
- postmarketOS, APQ8064 kernel removal announcement (Nov 2025):
  <https://postmarketos.org/edge/2025/11/17/apq8064-kernel-removed/>
- LKML / patchwork, "ARM: dts: nexus4: Initial dts" (v5, March 2025):
  <https://patchew.org/linux/20250316-lg-nexus4-mako-v5-1-79feae815a85@ixit.cz>
- AFTVnews, Fire TV source code notice (incomplete listings, 2015):
  <https://www.aftvnews.com/?p=9756>
- postmarketOS wiki, Amazon device category ("Booting" column):
  <https://wiki.postmarketos.org/wiki/Category:Amazon>
