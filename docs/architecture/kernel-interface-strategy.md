# Kernel Interface & Configuration Strategy

How one kernel research base serves two different OS projects without
deduplicating wrongly or diverging silently. Evidence: current
`configs/bueller.config`, `dts/qcom-apq8064-bueller.dts`,
`scripts/build-kernel.sh`, stock IKCONFIG (3.4 downstream), mainline
v6.6 sources. **No configuration was changed by this document** —
proposals are labelled as proposals.

## Capability matrix

| Capability | Both | HellFireOS (Android) only | HellFireCFW (Linux) only |
| --- | --- | --- | --- |
| APQ8064 platform, clocks (GCC/MMCC), RPM regulators, PMIC | ✓ | | |
| eMMC (mmci pl18x), GPT partitions, ext4 | ✓ | | (ro-root layout is userspace) |
| USB host (ci-hdrc), ath6kl_usb, atl1c+pci-e qcom | ✓ | | |
| DRM MSM + HDMI + Adreno 320 (a3xx fw) | ✓ (CFW display; Android *option B*) | Android *option A* instead uses KGSL/FB_MSM downstream stack — **not in mainline at all** | |
| Binder (`ANDROID_BINDER_IPC`) | | ✓ framework IPC — **currently unset in bueller config** (proposal P1) | not needed |
| Ashmem / memfd semantics | | ✓ era-dependent (`CONFIG_ASHMEM` staging on old branches; modern: memfd) — proposal with base choice | not needed |
| SELinux | | ✓ Android policy model (stock enforcing) | optional (Debian/ALARM policies differ) |
| KGSL (`CONFIG_MSM_KGSL`) | — | only on downstream-3.4 Android path; **does not exist in mainline** | — |
| QDSP6 legacy APR audio | | downstream path only | — (mainline machine driver absent for both) |
| systemd deps: cgroups v2 unified, namespaces, `CONFIG_FHANDLE`, overcommit sysctl expectations | | | ✓ (mostly already `y` in multi_v7; verify per distro minimums at rootfs time) |
| Modules + firmware loading (`request_firmware`, module signing off for dev) | ✓ | ✓ | ✓ |
| Thermal (tsens), watchdog, ramoops-style logging | ✓ | ✓ | ✓ |

## Separate configurations — yes, deliberately

- **Shared base:** `multi_v7_defconfig` (v6.6 pinned) is the common
  ancestor; `configs/bueller.config` is today's single Bueller delta.
- **HellFireOS profile (proposed, not applied):** bueller base +
  Android requirements for the *chosen* candidate (binder `y`, graphics
  path per candidate A vs D, vendor-specific options only on downstream
  kernels). Lives as `configs/hellfireos.config` when the base decision
  is made — not before.
- **HellFireCFW profile (proposed, not applied):** bueller base +
  distro minimums (systemd requirements, `CONFIG_OVERLAY_FS` if used,
  `CONFIG_NAMESPACES` already on) as `configs/hellfirecfw.config`.
- Divergence rule: a symbol goes in a project profile only with a named
  userspace consumer. Hardware/driver *facts* stay shared; config
  *choices* fork. Re-merge annually per kernel bump by diffing profiles
  against the new baseline (script-measured diff, as done in Phase 2).

## Proposals (documented, NOT applied)

- **P1 (Android):** enable `CONFIG_ANDROID_BINDER_IPC=y` in a future
  HellFireOS profile. Consequence: binder driver compiles into zImage;
  required by framework IPC on any Android base. No CFW impact.
- **P2 (Android, era-dependent):** ashmem vs memfd follows the AOSP
  branch; do not guess today.
- **P3 (both):** keep `DRM_MSM=y` (Phase-2 lesson: `=m` silently skips
  objects in zImage builds). Already in fragment; keep.
- **P4 (CFW, later):** verify systemd minimum kernel options against
  Debian/ALARM docs at rootfs time; multi_v7 already satisfies the
  common ones (`CGROUPS`, `NAMESPACES=y` measured).

## Firmware & driver dependency tracking

- Each driver ↔ firmware pairing is recorded in
  [hardware support](../research/bueller-hardware-support.md) (e.g.
  ath6kl_usb ↔ `ath6k/AR6004/hw3.0/fw.ram.bin`+`bdata.bin_usb`+per-unit
  `softmac.bin`; Adreno ↔ `qcom/a300_pm4.fw`/`a300_pfp.fw`).
- Proprietary firmware lives only in `~/Development/HellFire/firmware/`
  with provenance JSON; kernel builds reference it *by path at packaging
  time*, never by copying blobs into the repo.
- Kernel version pinning: one tag at a time (v6.6 current), tarball
  SHA-256 pinned in `build-kernel.sh`; bumps require re-running the
  driver audit script (`scripts/audit_apq8064.py <tag>`) and a config
  diff review before profiles move.

## Versioning/documentation discipline

Every config change lands with: measured baseline-vs-profile diff,
the userspace consumer named, and a compile result. DTS changes land
with provenance tags ([V]/[I]/[?]) as in the current skeleton.
Reproducibility state: host recipe verified (clang/LLVM, bc +
OpenSSL-3 caveats recorded in [bring-up](../research/bueller-kernel-bringup.md));
clean-environment rerun of the committed script remains an open item.

## Sources

Upstream kernel v6.6 tree (local, primary); stock IKCONFIG (primary
artifact); [bueller hardware support](../research/bueller-hardware-support.md);
[firmware inventory](../research/firmware-5.2.7.4-inventory.md).
