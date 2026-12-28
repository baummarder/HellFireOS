# Shared APQ8064 Testbed — Research

This document evaluates whether a separate, officially supported device can serve as a development
testbed for APQ8064 work, so that device-tree and driver development does not depend on touching the
Fire TV boot chain. It is a research note, not an installation guide. No flashing or unlocking steps are
recorded here.

Evidence labels follow the [README](../../README.md).

## Candidates

### Google Nexus 4 (`mako`) — preferred candidate

- **SoC:** Qualcomm APQ8064 (Snapdragon S4 Pro), quad-core Krait. *Verified* — LineageOS wiki device
  page for `mako`.
- **Same SoC family as the Fire TV:** the Fire TV uses APQ8064T; the Nexus 4 uses APQ8064. Mainline and
  community device-tree work is more directly transferable than for other candidates. *Verified* SoC
  names; transferability is a *Hypothesis* until compared register by register.
- **Upstream device tree:** an initial Nexus 4 device tree was posted to the kernel mailing list in March
  2025, with regulators, eMMC and volume keys reported working. *Reported* — LKML/patchwork threads.
- **postmarketOS:** the Nexus 4 is listed as archived. *Verified* — postmarketOS SoC page. This means no
  maintained postmarketOS image exists for it.
- **Official Android path:** AOSP lists `aosp_mako` / `full_mako-userdebug` for Nexus 4. *Verified*
  — Android Open Source Project device list.
- **Bootloader policy:** Google documents an official unlock process for Nexus devices released up to 2014
  (`fastboot oem unlock`). The process wipes user data. *Verified* — source.android.com, LineageOS wiki.
- **Caveat:** a 2013 report says the Nexus 4 sets a tamper flag if the bootloader was unlocked and an OTA
  detected it. *Reported*, from 2013; check current behaviour before relying on it.

### Google Nexus 7 2013 (`flo` / `deb`) — second candidate, with a correction

- **SoC (correction):** LineageOS lists the Nexus 7 (2013, `flo`) as **Qualcomm MSM8960T, Snapdragon S4
  Pro**. *Verified* — LineageOS wiki. An earlier statement in this repository said the Nexus 7 (2013) uses
  APQ8064. That was **incorrect or at least unsourced**. postmarketOS lists Nexus 7 (2013) under APQ8064,
  and a 2016 LKML post says the Nexus 7 and Nexus 4 use the same chip family. These sources disagree.
  *Conflicting*, unresolved.
- **Official unlock:** `fastboot oem unlock` on the 2013 Nexus 7, as documented by LineageOS and AOSP.
  *Verified*.
- **Usefulness:** the MSM8960 family is close to APQ8064 but not identical. Treat it as a second reference,
  not as an equivalent testbed.

## What the testbed can and cannot do

- **Can:** develop and test APQ8064-family device-tree fragments, GPU/display bring-up ideas, and kernel
  configuration work on an unlocked device. Results can be compared with the Fire TV's measured hardware.
- **Cannot:** prove anything about the Fire TV boot chain, the eFuse state, or the Fire TV's signing rules.
  Those are separate questions.
- **Cannot substitute for Fire TV hardware facts.** Board-level differences (power, memory, peripherals,
  revisions) must still be measured on the Fire TV.

## Practical notes

- Use only devices you own and can afford to lose data on. Unlocking erases user data (AOSP documentation).
- Keep the testbed separate from the Fire TV in your records. Label every research result with the device it
  came from.
- A used Nexus 4 is an inexpensive option, but its battery and storage age matter. This is a general
  observation, not a sourced claim.

## Open questions

1. Which parts of the Nexus 4 device tree (`qcom-apq8064*.dtsi`) match the Fire TV's measured peripherals?
2. Is the Nexus 4 `mako` device still supported by the current LineageOS branch? The wiki page exists;
   current branch status was **not** verified in this pass.
3. Do the MSM8960 and APQ8064 device trees in mainline differ in ways that matter for the Fire TV?

## Sources

- LineageOS wiki, Google Nexus 4 (`mako`): <https://wiki.lineageos.org/devices/mako/>
- LineageOS wiki, Google Nexus 7 (2013, `flo`): <https://wiki.lineageos.org/devices/flo>
- LineageOS wiki, Nexus 7 2013 build guide: <https://wiki.lineageos.org/devices/flo/build/>
- Android Open Source Project, device list and running instructions:
  <https://source.android.com/source/running?hl=cs>
- Android Open Source Project, building devices (unlock notes; Nexus binaries):
  <https://android.googlesource.com/platform/docs/source.android.com/+/2764d6f/src/source/building-devices.jd>
- postmarketOS wiki, Qualcomm Snapdragon 600 (APQ8064): <https://wiki.postmarketos.org/wiki/Qualcomm_Snapdragon_600_(APQ8064)>
- LKML/patchwork, Nexus 4 initial device tree (v5, March 2025): <https://patchew.org/linux/20250316-lg-nexus4-mako-v5-1-79feae815a85@ixit.cz>
- Android Police, BootUnlocker update (2013, tamper flag note): <https://www.androidpolice.com/2013/12/30/bootunlocker-updated-to-v1-5-1-adds-support-for-2013-nexus-7-and-tamper-flag-modification-on-nexus-4-and-nexus-5/>
