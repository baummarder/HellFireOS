# OS Paths — Android-based, Mainline Linux, and Stock-based Options

This document compares the realistic ways a custom operating system could run on `bueller`. It
is a **decision aid, not an install guide**. No path below is ready for users, and none of them
is usable before the boot-process questions in [boot process research](../research/boot-process.md)
are answered from primary sources.

Evidence labels follow the [README](../../README.md): **Verified**, **Reported**, **Hypothesis**,
**Unknown**, **Conflicting**, **Planned**.

## Shared blockers (apply to every path)

1. **Boot chain.** Any custom kernel or system has to be started by the device's bootloader. The
   acceptance rules, signing, and the reported eFuse downgrade barrier are unresolved. *Reported*
   for the eFuse; *Unknown* for the acceptance rules.
2. **Kernel and device-tree source.** A usable kernel needs drivers for this board. No public
   device tree exists for `bueller` in mainline Linux. *Verified* by the postmarketOS device category,
   which lists `amazon-bueller` with the "Booting" column set to "No".
3. **Proprietary blobs.** Amazon's firmware, GPU/Wi-Fi/Bluetooth binaries and the Fire OS apps are
   proprietary. HellFireOS never redistributes them (see [third-party tools](../tools/third-party-tools.md)).
   Any path must either reuse blobs the user extracts from their own device or go without them.

## Reference devices (corrected)

- **Google Nexus 4 (`mako`)** uses the APQ8064 SoC, the same family as the Fire TV's APQ8064T.
  *Verified* — LineageOS wiki. Official LineageOS support for `mako` ended after version 15.1
  (Android 8.1); a 2019 report confirms that official support was dropped. *Verified* — 9to5Google, 2019;
  LineageOS device history. The current LineageOS 22.1 device list was not checked in full, so presence
  or absence in newer builds is **Unknown** beyond that.
- **Google Nexus 7 (2013, `flo`/`deb`)** uses the **MSM8960T** SoC according to LineageOS. *Verified* —
  LineageOS wiki. An earlier version of this document called it APQ8064. That was **wrong** and has been
  corrected. postmarketOS and a 2016 LKML post list it under APQ8064, which conflicts with LineageOS.
  *Conflicting*, unresolved.
- **LineageOS 23** (2026) introduces groundwork for devices that are compatible with the mainline Linux
  kernel. *Reported* — Android Authority coverage of the LineageOS 23 release. Relevant to Option B, but
  not yet tested for this SoC.

## Option A — Android-based (AOSP 5.1.1 lineage)

- **Fit:** The device runs Fire OS 5, a fork of Android 5.1 (API 22). AOSP 5.1.1 (`5.1.1_r38`) is
  public. *Verified* — Wikipedia, Android Lollipop article; Amazon Developer lists AFTB at Android API 22.
- **Reference material:** Nexus 4 device-tree work and older LineageOS trees exist for the APQ8064 family, but
  they target other boards. They are useful as examples, not as ready-made ports.
- **Blockers specific to this path:** Android needs a device tree and vendor layer for this board, which do
  not exist publicly. The Fire OS 5 kernel source is needed as the reference. Amazon's source code notice
  page for Fire TV has historically been incomplete (AFTVnews, 2015), and a current listing for the 1st-gen
  kernel was **not found** in this research pass.
- **Status:** *Planned*, blocked by the shared blockers.

## Option B — Mainline Linux (postmarketOS-style)

- **Fit:** The postmarketOS SoC page lists APQ8064 as **Mainline: yes**. *Verified*. Nexus 7 (2013) and
  Nexus 4 (archived) are listed under that SoC page, which is the conflicting point noted above.
- **Upstream progress:** a March 2025 patch series adds an initial Nexus 4 device tree with working regulators,
  eMMC and volume keys. *Reported* — LKML / patchwork.
- **Change in 2025:** postmarketOS removed its separate APQ8064 kernel in November 2025 in favour of linux-next,
  linux-stable and linux-lts. *Verified*. Consequence: this path depends entirely on upstream kernel support.
- **Blockers specific to this path:** no upstream device tree for `bueller`. A custom device tree would have
  to be written from hardware facts that are still partly unknown (see [hardware notes](../research/hardware.md)).
  Display, GPU and remote input all need validation.
- **Status:** *Planned*, blocked by the shared blockers and the missing `bueller` device tree.

## Option C — Stock-based (Fire OS 5 userspace on the Amazon kernel)

- **Fit:** Keeps the Amazon kernel and boot chain. The most conservative option regarding hardware risk. The
  stock-based research so far (temporary root, debloating, launcher replacement) is in the
  [stock Fire OS guide](../guides/stock-fire-os.md).
- **Limits:** Improvements stay inside Amazon's kernel and security model. Temporary root depends on the stock
  Fire OS 5.2.7.4 build and does not persist across updates or reboots. *Reported* — toolkit README and
  compatibility notes.
- **Status:** *Investigated* for user-level changes. A replacement system on this path is *Hypothesis*.

## Not considered

- **Newer Fire OS (6, 7, 8) or Vega OS:** The 1st-gen device stops at Fire OS 5 (Amazon Developer). Newer
  models use different SoCs and Android levels.
- **Generic Android TV images:** The device is pre-Treble and has no vendor split. Not applicable without a
  device-specific port. *Reported* — toolkit README (no official LineageOS build).

## Recommended research order

1. Answer the boot-process questions (partitions, acceptance rules, eFuse scope) from primary sources. This
   gates every option.
2. Find Amazon's source code publication for the 1st-gen kernel (AFTB, Fire OS 5.2.7.4). Not found yet.
   Its completeness decides whether Option A or B can start at all.
3. Use the Nexus 4 device-tree work as **reference** material. Do not copy board-specific values without
   checking them against this device. See [testbed research](strands.md) and the testbed note.
4. Decide between Option A (Android userspace, larger scope) and Option B (mainline Linux, smaller userspace,
   more kernel work) only after steps 1 and 2.

## Sources

- Amazon Developer, Fire OS overview (AFTB, AFTM and other device/OS mappings):
  <https://developer.amazon.com/es/docs/fire-tv/fire-os-overview.html>
- Wikipedia, *Android Lollipop* (5.1.1 final release, AOSP availability, Fire OS 5 fork):
  <https://en.wikipedia.org/wiki/Android_Lollipop>
- LineageOS wiki, Google Nexus 4 (`mako`): <https://wiki.lineageos.org/devices/mako/>
- LineageOS wiki, Google Nexus 7 (2013, `flo`): <https://wiki.lineageos.org/devices/flo>
- 9to5Google, Nexus 4 loses official LineageOS support (2019): <https://9to5google.com/2019/07/29/nexus-4-galaxy-s9-lose-official-lineageos-support/>
- Android Authority, LineageOS 23 release (mainline-kernel groundwork): <https://www.androidauthority.com/lineageos-23-release-3604073/>
- postmarketOS wiki, Qualcomm Snapdragon 600 (APQ8064): <https://wiki.postmarketos.org/wiki/Qualcomm_Snapdragon_600_(APQ8064)>
- postmarketOS, APQ8064 kernel removal (Nov 2025): <https://postmarketos.org/edge/2025/11/17/apq8064-kernel-removed/>
- LKML/patchwork, Nexus 4 initial device tree (v5, March 2025): <https://patchew.org/linux/20250316-lg-nexus4-mako-v5-1-79feae815a85@ixit.cz>
- AFTVnews, Fire TV source code notice (incomplete listings, 2015): <https://www.aftvnews.com/?p=9756>
- postmarketOS wiki, Amazon device category: <https://wiki.postmarketos.org/wiki/Category:Amazon>
