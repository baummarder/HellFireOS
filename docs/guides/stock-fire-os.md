# Working With Stock Fire OS on `bueller` — An Original Overview

This guide explains, in original words, what modifying **stock Fire OS** on the
first-generation Fire TV (`bueller`) currently involves, based on research of the XDA
reference thread and the companion Fire TV Bueller Toolkit. It is **not** a reproduction of
either source, and it is **not** a HellFireOS installation guide — HellFireOS does not exist
as a bootable system yet.

> **Access note:** The XDA thread sits behind a bot challenge that blocked automated
> retrieval during research. Facts below are drawn from the publicly readable toolkit
> documentation (which implements the same temporary-root/debloat/launcher workflow) and
> are attributed as *Reported*. Always verify details in the original thread before acting
> on your own hardware.

## Three things that must not be confused

| Concept | What it is | What it is not |
| --- | --- | --- |
| Stock Fire OS modification | Disabling Amazon packages/services and changing settings on the original Amazon system | A new operating system |
| Temporary root | A Dirty COW (CVE-2016-5195) page-cache overlay that yields a root shell **until reboot** | Permanent root; a bootloader unlock; written partitions |
| HellFireOS | The long-term goal of this project: an alternative OS for `bueller` | Something you can install today |

Third-party apps commonly involved in the stock environment (alternative launcher, an
optional FOSS app store) are ordinary Android apps running on Fire OS — they do not replace
the OS. See [third-party tools](../tools/third-party-tools.md).

## Compatibility — exactness matters

The toolkit's workflow was exercised on one exact target. Assume **nothing** transfers to
other builds without checking:

| Property | Tested value (Reported) |
| --- | --- |
| `ro.product.model` | `AFTB` |
| `ro.product.device` | `bueller` |
| `ro.build.version.sdk` | `22` (Android 5.1.1) |
| `ro.build.version.incremental` | `656639420` (Fire OS 5.2.7.4) |
| Stock `/system/bin/run-as` SHA-256 | `2b7d8d94b4cafa15ad8c55644b835a24d39217e94f2c5b4c9221256055f37864` |

You can read the first four properties on your own device with `adb shell getprop`
(standard Android tooling). The toolkit refuses other models/codenames/API levels and
requires an explicit override flag for untested builds.

## Temporary root — behaviour and limits (Reported)

- Mechanism: Dirty COW overlays the page-cache copy of `/system/bin/run-as`; commands then
  run as `uid=0(root)` under SELinux context `u:r:shell:s0`.
- **Reboot restores the original binary.** Root must be re-established after every reboot
  when needed. The overlay is in-memory only.
- **Nothing is written to boot/recovery/aboot/system/eMMC partitions** by the toolkit.
  Persistent changes are limited to disabled-package state, settings, and installed APKs.
- Fire OS's SELinux policy prevents the root process from reading a staged script in
  `/data/local/tmp`; the toolkit therefore issues package-manager commands directly.

## Debloating — scope and the boot constraint (Reported)

- The aggressive profile disables packages for OTA, telemetry, ads, Alexa, Amazon media,
  marketplace, non-recovery casting, sync, tutorials, and support — while preserving the
  receiver/WhisperPlay packages paired virtual remotes need.
- **Critical constraint:** HomeStarter requires the stock launcher package
  (`com.amazon.tv.launcher`) to remain *enabled* to finish boot on the tested firmware.
  Disabling it can leave the next boot stuck. The reported workaround force-stops the stock
  launcher's process after boot, then starts the replacement.
- One global ADB switch: disabling "USB debugging" also kills network ADB and host-side
  helpers. Do not turn it off until a tested control path remains.

## Risks and prerequisites

- **Own the hardware and be able to recover it.** Keep power stable throughout.
- **Verify identity first** (table above). Wrong model/build assumptions are how devices break.
- **Read the exact package list** before any debloat; disabling the wrong package can
  remove your control path (remote receiver, ADB) or break boot (above).
- **Expect version fragility:** the root path depends on the exact `run-as` binary and
  kernel behaviour of one build; updates can remove it.
- **Rollback exists but is partial:** the toolkit records disabled packages/settings and can
  re-enable its own changes; it does not uninstall the replacement launcher.
- This overview intentionally omits step-by-step exploit reproduction. Use the primary
  sources below, on hardware you own, and understand each step before running it.

## Primary sources

- XDA reference thread (temp root + debloat + Projectivy/Aurora on Fire OS 5.2.7.4):
  <https://xdaforums.com/t/root-guide-aftb-bueller-fire-os-5-2-7-4-temp-root-debloat-projectivy-and-aurora.4801644/>
- Fire TV Bueller Toolkit (documented workflow, boundaries, tested-build table):
  <https://github.com/Delitants/firetv-bueller-toolkit>

## Where HellFireOS fits

None of the above installs HellFireOS. It describes the stock system HellFireOS research
starts from. The project's own direction and open questions live in
[architecture notes](../architecture/hellfireos-architecture.md) and the
[roadmap](../../ROADMAP.md).
