# Boot Process Research — `bueller`

Status: **research questions only.** Nothing in this document claims that an alternative
boot path exists for current units. Statements are labelled *Verified* (published
specification/documentation), *Reported* (community/tooling findings), or *Unknown*.

## What can be stated today

- The device runs a locked historical boot chain (Qualcomm APQ8064 platform, Android
  5.1.1 base). **Reported** — toolkit compatibility notes.
- Historical public unlock work targeted old bootloader generations (e.g. the
  `firetv_bootloader_unlock` project linked by the toolkit). **Reported.**
- Reports indicate Amazon's 51.1.4.1 update permanently closed a downgrade route by
  programming an eFuse, and the toolkit's tested unit is much newer than the unlockable
  generations. **Reported, unverified by HellFireOS** — until someone documents the fuse
  state and version mapping from primary sources, treat downgrade/unlock assumptions as unsafe.
- On the toolkit's tested unit, `adb reboot edl` only rebooted to normal Lab126 USB ADB;
  no usable fastboot or EDL flashing interface was established. **Reported.**
- eMMC chip-off/ISP access has been documented by hardware hackers, but it is invasive and
  does not by itself produce a compatible ROM or safely undo a fused bootloader policy.
  **Reported.**

## Unknowns (the actual research backlog)

1. Partition layout and sizes for Fire OS 5.2.7.4, and which partitions are writable at all
   under the stock SELinux/bootloader policy.
2. Bootloader versioning across hardware revisions; which units (if any) still match the
   historical unlock generations, and how to identify them without risk.
3. The exact role of `aboot` on this device and whether any signed-image acceptance path
   exists for custom kernels/ramdisks.
4. Recovery behavior: what the stock recovery can/cannot do on 5.2.7.4, and whether
   recovery images for this build circulate from trustworthy sources.
5. Whether community kernel work (e.g. postmarketOS device notes) boots on comparable
   hardware or only on paper.

## Safety rule for this research area

Until questions 1–4 are answered from primary sources, **no document in this repository
will describe flashing, unlocking, or downgrading steps for `bueller`**. Wrong guesses here
brick devices permanently (fused eFuses cannot be unburned).

## Sources

- Toolkit compatibility notes (unlock history, EDL/fastboot test, eMMC note):
  <https://github.com/Delitants/firetv-bueller-toolkit/blob/main/docs/compatibility.md>
- Historical unlock project referenced there:
  <https://github.com/rhcp011235/firetv_bootloader_unlock>
- postmarketOS bueller notes (research lead):
  <https://wiki.postmarketos.org/wiki/Amazon_Fire_TV_%28amazon-bueller%29>
- XDA bueller development threads (historical TWRP/prerooted-image context; version-bound):
  <https://xdaforums.com/fire-tv/development/>
