# HellFireOS Architecture — Goals, Constraints, Research Questions

HellFireOS does not exist as a bootable system today. This document records the constraints
any future implementation must satisfy and the questions that have to be answered first.
Nothing here is a claim of progress.

## Goal

An open-source alternative operating system for the first-generation Amazon Fire TV
(`bueller`) that gives device owners more control over their hardware and software —
understandable, repairable, and maintainable by its community. See the
[device profile](../device/bueller.md) for the hardware baseline.

## Confirmed constraints (with evidence)

- **Locked boot chain with a downgrade barrier.** Public unlock work targeted old bootloader
  generations. Community reports describe stock 51.1.4.1 and newer as protected by an eFuse that
  blocks older bootloaders. (*Reported* — see
  [boot process research](../research/boot-process.md).)
- **No generic-image shortcut.** The device predates Project Treble, and no official
  LineageOS `bueller` build exists. CoreELEC targets Amlogic platforms, not this
  Qualcomm APQ8064 device. (*Verified* Android API level 22 via Amazon Developer documentation;
  *Reported* for the missing LineageOS build and the CoreELEC point — toolkit compatibility notes.)
- **32-bit ARMv7 SoC** (Qualcomm APQ8064T, Krait 300, Adreno 320). Any kernel/userspace
  plan must live within current upstream support for this platform generation. The APQ8064
  device tree exists in mainline Linux. (*Verified specs — device profile.*)
- **Stock-system coupling.** Today the device boots Android 5.1.1 (Fire OS 5.2.7.4) and
  its boot completion depends on Amazon's HomeStarter/stock launcher. Any replacement
  must either satisfy or replace that coupling — currently an open question, not a design.

## Possible approaches (hypotheses to evaluate, in research order)

1. **Stock-kernel-based system** — keep the stock kernel/bootloader contract and replace
   userspace. Smallest hardware risk; inherits Android 5.1-era kernel limits and Amazon's
   signing/boot constraints. *Status: hypothesis; depends on boot-process answers.*
2. **Upstream kernel on stock boot chain** — only viable if a signed or acceptance path
   for custom kernel/ramdisk exists on target units. *Status: blocked on research
   questions 1–4 in boot-process notes.*
3. **Community kernel trees** (postmarketOS `amazon-bueller` work; a freedreno wiki page reports a
   `firetv-drm` kernel branch and a `bueller` defconfig) as a hardware support reference.
   *Status: leads to evaluate; compatibility unverified.*

## Research questions (in order)

1. Partition layout, boot signing/acceptance, and rollback state on Fire OS 5.2.7.4 units.
   *Partly answered:* the eFuse downgrade barrier is reported from 2014–2015 sources (see
   boot-process notes); the partition layout is still open.
2. Which hardware revisions exist, and how bootloader generations map to them. *Open.*
3. Kernel/driver availability for APQ8064 + Adreno 320 in current upstream/community trees.
   *Partly answered:* Adreno 320 is an A3xx GPU; the Freedreno stack and the MSM DRM driver are
   mainline; the APQ8064 device tree exists in mainline. Whether a working board configuration
   exists is still open. See [hardware notes](../research/hardware.md).
4. Input path: Bluetooth remote pairing and HDMI-CEC under a non-stock userspace. *Open.*
5. Display path: HDMI output modes and HDCP expectations for a replacement compositor. *Open.*
6. Update/recovery strategy that can never strand a user's only copy of original firmware. *Open.*

## Non-goals (for now)

- No installs, images, or flashing instructions will be published until the boot-process
  questions above are answered from primary sources.
- No claims about compatibility with other Fire TV models — `bueller` only.
- No redistribution of third-party firmware, blobs, or APKs; upstream licenses govern
  ([third-party tools](../tools/third-party-tools.md)).
