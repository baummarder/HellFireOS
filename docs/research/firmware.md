# Firmware Research — Stock Fire OS on `bueller`

Original research summary. Primary sources: the XDA thread linked below and the companion
[Fire TV Bueller Toolkit](https://github.com/Delitants/firetv-bueller-toolkit). Nothing here
is copied from those sources; see the
[stock Fire OS guide](../guides/stock-fire-os.md) for the evidence labels used throughout.

## Fire OS 5.2.7.4 in outline

- **Build identity (Reported — toolkit tested unit):** Fire OS 5.2.7.4, Android 5.1.1,
  API 22, incremental build `656639420`; `ro.product.model` `AFTB`,
  `ro.product.device` `bueller`.
- **SELinux policy matters.** The toolkit reports that this Fire OS policy prevents the
  temporary-root process from executing a staged shell script from `/data/local/tmp`, so its
  workflow runs package-manager commands directly through the root process instead.
  *Reported by the toolkit authors.*
- **One global ADB switch.** On Fire OS 5, turning off "USB debugging" also stops network
  ADB and any host-side launcher helper. The toolkit warns not to disable it until a tested
  physical or virtual control path remains. *Reported.*

## Temporary root: mechanism and limits

- The working method uses **CVE-2016-5195 ("Dirty COW")** to overlay the page cache entry
  for `/system/bin/run-as`, yielding a temporary root shell (`uid=0(root)`,
  `u:r:shell:s0`). **Reported — exercised by the toolkit authors on the exact tested build.**
- **Root disappears on reboot.** The overlay is in-memory; a reboot restores the original
  `run-as` binary. The helper must be re-run after every reboot when root is needed.
  *Reported.*
- **No partition is written.** The toolkit states it never writes boot, recovery, aboot,
  system, or eMMC block devices, and claims no persistent-root or bootloader-unlock path.
  *Reported.*
- Persistent effects that *do* survive reboot in that workflow: disabled-package state,
  changed settings (e.g. telemetry), and an installed launcher APK. *Reported.*

## Debloating and the stock launcher constraint

- The toolkit's aggressive profile disables Amazon packages for OTA, telemetry, ads,
  Alexa, Amazon media, marketplace, non-recovery casting, sync, tutorials, and support —
  while preserving packages needed by paired virtual remotes. Its authors warn readers to
  review the exact package list before running anything of the kind. *Reported.*
- **Boot constraint (important):** Fire OS HomeStarter requires the stock launcher package
  to remain *enabled* to complete boot on the tested firmware. Disabling
  `com.amazon.tv.launcher` can leave HomeStarter stuck on the next boot. The reported
  workaround is to force-stop the stock launcher's process *after* boot and then start the
  replacement launcher. *Reported by the toolkit authors on their tested unit.*
- Accessibility-service based launch switching (FTVLaunchX) was **rejected by this Fire OS
  build's authorizer** on the tested unit and did not provide verified HOME interception.
  *Reported.*

## Stock kernel identity (measured from the official package, 2026-12-28)

Static analysis of the official 5.2.7.4 update package (see
[firmware inventory](firmware-5.2.7.4-inventory.md)) establishes: kernel
**Linux 3.4.0-perf** (gcc 4.8, SMP PREEMPT), `CONFIG_MACH_APQ8064_BUELLER=y`
with ATAG parameter passing and **no appended DTB** (`CONFIG_USE_OF` unset),
downstream FB_MSM/KGSL graphics, QDSP6 audio, WCNSS Bluetooth, and
loadable `ath6kl_usb` WLAN / `alx` Ethernet modules. There is no stock DTB
to extract; board-level hardware description must come from other sources.

## What this means for HellFireOS

Stock-Fire-OS modification research answers questions about the *starting point* (what the
device runs today, which services can be disabled, where boot depends on Amazon components).
It does **not** provide a bootable alternative OS, a bootloader unlock, or persistent root.
HellFireOS treats this body of work as background research; see
[architecture notes](../architecture/hellfireos-architecture.md).

## Sources

- XDA reference thread (primary community source; read online before relying on details):
  <https://xdaforums.com/t/root-guide-aftb-bueller-fire-os-5-2-7-4-temp-root-debloat-projectivy-and-aurora.4801644/>
- Fire TV Bueller Toolkit (companion implementation and tested-build notes):
  <https://github.com/Delitants/firetv-bueller-toolkit>
