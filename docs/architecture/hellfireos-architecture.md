# HellFireOS Architecture — Goals, Constraints, Research Questions

HellFireOS does not exist as a bootable system today. This document records the constraints
any future implementation must satisfy and the questions that have to be answered first.
Nothing here is a claim of progress.

> **Phase 4 update (2026-12-28):** detailed designs now live alongside this
> document — [system overview](system-overview.md) (both projects),
> [HellFireOS/Android architecture](hellfireos-android-architecture.md),
> [HellFireCFW/Linux architecture](hellfirecfw-linux-architecture.md),
> [shared hardware foundation](shared-hardware-foundation.md),
> [kernel interface strategy](kernel-interface-strategy.md), and
> [build infrastructure](build-infrastructure.md). The constraints below
> remain in force; the "possible approaches" list is superseded as a
> decision record by the Phase-4 candidate evaluations (no base chosen).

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
3. **Community kernel trees** (postmarketOS/Nura `amazon-bueller` work — whose downstream
   APQ8064 fork kernel was removed in November 2025 in favour of mainline kernels; a
   freedreno wiki page reports a `firetv-drm` kernel branch (Linux 3.4.0, verified reachable
   in the 2026-12-28 audit) and `bueller_rob_defconfig`) as a hardware support reference.
   *Status: leads to evaluate; compatibility unverified.* See the reframed comparison in
   [development status](../research/DEVELOPMENT_STATUS.md) §E.

## Research questions (in order)

1. Partition layout, boot signing/acceptance, and rollback state on Fire OS 5.2.7.4 units.
   *Partly answered:* the eFuse downgrade barrier is reported from 2014–2015 sources (see
   boot-process notes); a 2014 single-unit GPT partition table is reported there, but the
   5.2.7.4/revision layout is still open. Prioritised investigations:
   [next steps](../research/NEXT_STEPS.md).
2. Which hardware revisions exist, and how bootloader generations map to them. *Open.*
3. Kernel/driver availability for APQ8064 + Adreno 320 in current upstream/community trees.
   *Partly answered (audit-verified 2026-12-28):* Adreno 320 is an A3xx GPU; Mesa documents
   Freedreno GLES for Adreno 2xx–6xx (Turnip Vulkan is 6xx-only); the MSM DRM driver and the
   APQ8064 DTSI are mainline (v6.6 path `qcom/qcom-apq8064.dtsi`), but mainline has no
   `bueller` board DTS — only flo/qs600/ifc6410/yuga boards. Whether a working board
   configuration exists is still open. See [hardware notes](../research/hardware.md) and
   [development status](../research/DEVELOPMENT_STATUS.md) §C.
4. Input path: Bluetooth remote pairing and HDMI-CEC under a non-stock userspace. *Open.*
5. Display path: HDMI output modes and HDCP expectations for a replacement compositor. *Open.*
6. Update/recovery strategy that can never strand a user's only copy of original firmware. *Open.*

## Non-goals (for now)

- No installs, images, or flashing instructions will be published until the boot-process
  questions above are answered from primary sources.
- No claims about compatibility with other Fire TV models — `bueller` only.
- No redistribution of third-party firmware, blobs, or APKs; upstream licenses govern
  ([third-party tools](../tools/third-party-tools.md)).
