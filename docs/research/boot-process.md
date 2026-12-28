# Boot Process Research — `bueller`

Status: **research questions only.** Nothing in this document claims that an alternative
boot path exists for current units. Statements are labelled *Verified* (published
specification/documentation), *Reported* (community/tooling findings), or *Unknown*.

## What can be stated today

- The device runs a locked historical boot chain (Qualcomm APQ8064 platform, Android
  5.1.1 base). **Reported** — toolkit compatibility notes and toolkit README.
- Historical public unlock work targeted old bootloader generations (e.g. the
  `firetv_bootloader_unlock` project linked by the toolkit, and bootloader-unlock threads from
  2014–2016 on XDA). **Reported.**
- **Downgrade barrier (eFuse).** Community reporting from 2014–2015 (AFTVnews, SlashGear, XDA)
  describes stock Fire OS **51.1.4.1** as the update that added a kernel service which blows an
  eFuse when an older bootloader is used. Reporters describe the outcome as: stock 51.1.4.1 or
  newer cannot be downgraded again. **Reported** — the mechanism and the exact fuse behaviour have
  not been checked against a primary source (Amazon documentation or hardware analysis).
- **Last downgradable stock build (Reported).** Several 2014–2015 reports name
  `51.1.4.0` as the last stock build without that eFuse. Two distinct 51.1.4.0 builds exist:
  `51.1.4.0_user_514006420` and `51.1.4.0_user_514005520`. The second is not a typo. AFTVnews
  reporting describes it as not XBMC-compatible and recommends the `514006420` build. **Reported**
  — which of the two builds the eFuse rule applies to is not settled from the sources.
- **Unlockable bootloader generation (Reported).** The 2014–2016 unlock work targets bootloader
  generation `51.1.0.2`. Those threads describe loading an older bootloader onto a device that has
  already run 51.1.4.1 or newer as harmful, because the eFuse then blocks the old bootloader. This
  is the reason this document does not describe any such procedure.
- **Tested unit.** The toolkit's tested unit runs Fire OS 5.2.7.4, which is newer than 51.1.4.1.
  If that unit was ever updated from a 51.1.4.1-or-newer stock build, the eFuse condition is likely
  present. *Hypothesis — unverified on hardware.*
- On the toolkit's tested unit, `adb reboot edl` only rebooted to normal Lab126 USB ADB; no usable
  fastboot or EDL flashing interface was established. **Reported.**
- eMMC chip-off/ISP access has been documented by hardware hackers (2015 write-ups). It is invasive
  and does not by itself produce a compatible ROM or safely undo a fused bootloader policy.
  **Reported.**
- **Partition layout (Reported, single 2014 unit).** The freedreno community wiki (edited
  2014-09-13) publishes a `gdisk -l /dev/mmcblk0` listing: a 7.3 GiB GPT with 20 partitions —
  `persist` 8 MiB, `goldpersist` 8 MiB, `modem` 16 MiB, `sbl1` 128 KiB, `sbl2` 256 KiB,
  `sbl3` 512 KiB, `tz` 512 KiB, `rpm` 512 KiB, `aboot` 1024 KiB, `boot` 10 MiB,
  `recovery` 10 MiB, `diag` 32 MiB, `splash480p` ~1.2 MiB, `splash720p` ~2.7 MiB,
  `splash1080p` 6 MiB, `ssd` 8 KiB, `misc` 1024 KiB, `system` 768 MiB, `cache` 768 MiB,
  `userdata` ~5.7 GiB. The wiki reports LK selects partitions by name. The same page
  describes a repartitioning approach for Linux installation; this is a lead only, its
  commands are **not** reproduced here, and applicability to 5.2.7.4 units is *Unknown*.
- **Historical signature bypass (Reported, 2014).** The freedreno wiki attributes the
  old-generation bypass to CVE-2014-0973 (incomplete signature parsing during boot image
  authentication). Historical context for old bootloader generations only; no evidence in
  this repository that it applies to 51.1.4.1+ units, and no steps are reproduced here.

## Unknowns (the actual research backlog)

1. Partition layout and sizes **on Fire OS 5.2.7.4 units and across revisions** — confirm or
   refute the 2014 table above read-only — and which partitions are writable at all
   under the stock SELinux/bootloader policy.
2. Bootloader versioning across hardware revisions. Which units still match the historical unlock
   generations, and how to identify them without risk. Whether the eFuse state can be read at all
   without changing it is **unknown**.
3. The exact role of `aboot` on this device and whether any signed-image acceptance path exists for
   custom kernels/ramdisks.
4. Recovery behaviour: what the stock recovery can and cannot do on 5.2.7.4, and whether recovery
   images for this build circulate from trustworthy sources.
5. Whether community kernel work boots on comparable hardware or only on paper. The freedreno wiki
   mentions a `firetv-drm` kernel branch and `bueller_rob_defconfig`; both were verified
   reachable in the 2026-12-28 audit and the branch identifies as Linux 3.4.0, but booting
   was not verified. postmarketOS lists the device as not booting ("Booting: No", earlier
   pass; re-fetch bot-blocked in the audit), and its downstream APQ8064 fork kernel was
   removed in November 2025 in favour of mainline kernels (project blog, audit-read).
6. Debug access. Community notes mention a debug UART at 1.8 V logic level; the 2014 freedreno
   wiki reports `console=ttyHSL2,115200,n8`. Whether this UART is present and usable on
   current revisions is **unknown**; this document does not describe how to reach it.

## Safety rule for this research area

Until questions 1–4 are answered from primary sources, **no document in this repository
will describe flashing, unlocking, or downgrading steps for `bueller`**. Wrong guesses here
brick devices permanently (fused eFuses cannot be unburned). The 2014–2017 community reports
themselves record bricked devices from this exact kind of attempt.

## Sources

- Toolkit README (tested firmware, boundaries, LineageOS statement):
  <https://github.com/Delitants/firetv-bueller-toolkit/blob/main/README.md>
- Toolkit compatibility notes (unlock history, EDL/fastboot test, eMMC note; located and read
  in the 2026-12-28 audit — claims remain *Reported*, secondary to the toolkit authors'
  tested unit):
  <https://github.com/Delitants/firetv-bueller-toolkit/blob/main/docs/compatibility.md>
- eFuse explanation, 51.1.4.1 (AFTVnews, 2015):
  <https://www.aftvnews.com/amazon-fire-tvs-efuse-explained-rooted-devices-not-at-risk-of-bricking/>
- Firmware/eFuse reporting (SlashGear, 2015):
  <https://www.slashgear.com/amazon-fire-tv-update-bricking-rooted-devices-05358586/>
- Bootloader unlock thread for bueller (XDA):
  <https://xdaforums.com/t/firetv-1-bueller-full-bootloader-unlock.3031867/>
- Prerooted stock images thread, which discusses the 51.1.4.1 eFuse (XDA):
  <https://xdaforums.com/t/firetv-1-bueller-prerooted-stock-images-5-2-7-3_r1.2882337/>
- AFTVnews, 51.1.4.0 build variants (2014):
  <https://www.aftvnews.com/?p=2567>
- Historical unlock project referenced by the toolkit:
  <https://github.com/rhcp011235/firetv_bootloader_unlock>
- postmarketOS device category ("Booting" column):
  <https://wiki.postmarketos.org/wiki/Category:Amazon>
- freedreno community wiki, Fire TV page (kernel and hardware lead, unverified):
  <https://github.com/freedreno/freedreno/wiki/FireTV>
