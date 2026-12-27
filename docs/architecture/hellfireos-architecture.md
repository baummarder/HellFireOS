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

- **Locked historical boot chain.** Public unlock work targeted old bootloader
  generations; newer units are reported fused against downgrade. (*Reported* — see
  [boot process research](../research/boot-process.md).)
- **No generic-image shortcut.** The device predates Project Treble, and no official
  LineageOS `bueller` build exists. CoreELEC targets Amlogic platforms, not this
  Qualcomm APQ8064 device. (*Reported* — toolkit compatibility notes.)
- **32-bit ARMv7 SoC** (Qualcomm APQ8064T, Krait 300, Adreno 320). Any kernel/userspace
  plan must live within current upstream support for this platform generation.
  (*Verified specs — device profile.*)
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
3. **Community kernel trees** (e.g. postmarketOS `amazon-bueller` work) as a hardware
   support reference. *Status: lead to evaluate; compatibility unverified.*

## Research questions (in order)

1. Partition layout, boot signing/acceptance, and rollback state on Fire OS 5.2.7.4 units.
2. Which hardware revisions exist, and how bootloader generations map to them.
3. Kernel/driver availability for APQ8064 + Adreno 320 in current upstream/community trees.
4. Input path: Bluetooth remote pairing and HDMI-CEC under a non-stock userspace.
5. Display path: HDMI output modes and HDCP expectations for a replacement compositor.
6. Update/recovery strategy that can never strand a user's only copy of original firmware.

## Non-goals (for now)

- No installs, images, or flashing instructions will be published until the boot-process
  questions above are answered from primary sources.
- No claims about compatibility with other Fire TV models — `bueller` only.
- No redistribution of third-party firmware, blobs, or APKs; upstream licenses govern
  ([third-party tools](../tools/third-party-tools.md)).
