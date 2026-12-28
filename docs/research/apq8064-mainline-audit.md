# Mainline APQ8064 Audit — Kernel v6.6 (I-2 Results)

Host-side audit of upstream APQ8064 support, produced 2026-12-28 by
[`scripts/audit_apq8064.py`](../../scripts/audit_apq8064.py) against the
pinned **v6.6** kernel tree (plus manual source checks noted inline). No
device was involved. Companion: [development status](DEVELOPMENT_STATUS.md)
§C, [firmware inventory](firmware-5.2.7.4-inventory.md) for the stock side.

## Board device trees in mainline

Present in `arch/arm/boot/dts/qcom/` at v6.6:

- `qcom-apq8064-asus-nexus7-flo.dts`
- `qcom-apq8064-cm-qs600.dts`
- `qcom-apq8064-ifc6410.dts`
- `qcom-apq8064-sony-xperia-lagan-yuga.dts`
- includes: `qcom-apq8064.dtsi`, `qcom-apq8064-v2.0.dtsi`,
  `qcom-apq8064-pins.dtsi`

**No `bueller` board DTS exists in mainline.** The four board files are
templates for enablement patterns (regulators, pins, display path), not
evidence that this board boots.

## SoC DTSI inventory (`qcom-apq8064.dtsi`, v6.6)

| Node | Compatible | Note |
| --- | --- | --- |
| `gpu: adreno-3xx@4300000` | `qcom,adreno-320.2`, `qcom,adreno` | exact `bueller` GPU revision |
| `hdmi: hdmi-tx@4a00000` | `qcom,hdmi-tx-8960` | HDMI transmitter |
| `dsi0: dsi@4700000` | `qcom,apq8064-dsi-ctrl` | DSI controller 0 |
| `dsi1: dsi@5800000` | `qcom,mdss-dsi-ctrl` | DSI controller 1 (MDSS flavour) |
| `usb1/3/4: usb@125xxxx` | `qcom,ci-hdrc` | ChipIdea host controllers |
| `sdcc1/3/4: mmc@12xxxxx` | `arm,pl18x` | eMMC/SD hosts |
| PMIC | `qcom,pm8921` + gpio/mpp/rtc/pwrkey/adc children | |
| MDP IOMMUs | `qcom,apq8064-iommu` ×2 | display MMUs |

Counts: 34 nodes `status = "disabled"`, **0** `status = "okay"` in the
DTSI — by design, a board file enables what the board wires. **No Ethernet
node exists in the DTSI** (*Verified*), consistent with stock using an
external ALX-family controller (see the
[firmware inventory](firmware-5.2.7.4-inventory.md)): mainline has an
`alx` driver, so the gap is board wiring/PCIe/routing knowledge, not a
missing driver family.

## GPU: the A320 firmware question is settled

Source-level answer (v6.6 `drivers/gpu/drm/msm/adreno/adreno_device.c`,
gpulist entry `.revn = 320`, family `ADRENO_3XX`):

- PM4 firmware: `a300_pm4.fw`
- PFP firmware: `a300_pfp.fw`

linux-firmware presence (kernel.org HEAD checks, 2026-12-28): both
`qcom/a300_pm4.fw` and `qcom/a300_pfp.fw` exist (HTTP 200); no
`qcom/a320_pfp.fw` exists (404) — **and none is needed**, because the
320 entry requests the A300 files. This closes the firmware-naming
unknown from earlier research passes.

Two further mainline facts relevant to a future board DTS:

- Mesa's Freedreno GLES driver covers Adreno 2xx–6xx; Turnip (Vulkan)
  is 6xx-only with no plans for earlier generations. The `bueller` path
  is therefore GLES + MSM DRM, full stop.
- `adreno_gpu.c` special-cases A320: if the board DTS provides no OPP
  table, the driver falls back to a fixed 450 MHz operating point with a
  warning ("ancient hw with ancient DT bindings"). A first bring-up does
  not strictly need a correct OPP table for this GPU.

## Host build verification (M-1 host recipe, 2026-12-28)

Measured on this development host (no cross-gcc installed; builds used
host clang/LLVM):

- `make ARCH=arm LLVM=1 multi_v7_defconfig` — **succeeded**.
- `make ARCH=arm LLVM=1 qcom/qcom-apq8064-ifc6410.dtb` — **succeeded**
  (37,551-byte DTB produced via the in-tree dtc).
- Config check of that `multi_v7_defconfig` result (`.config` grep,
  Audit-verified): `CONFIG_DRM_MSM_HDMI=y` is on, but `CONFIG_ATH6KL`,
  `CONFIG_ALX` and `CONFIG_ATL1C` are all **not set** — a `bueller`-targeted
  config must enable `ath6kl_usb` and `atl1c` explicitly (Bluetooth
  transport for AR3002 still to be determined).
- `make ARCH=arm LLVM=1 zImage` — two host-environment blockers found and worked around:
  1. `bc(1)` is not installed (no sudo in the audit environment), failing
     `include/generated/timeconst.h` generation. GNU bc 1.07.1 was built from
     source into a `/tmp` prefix (its `ed`-dependent libmath step reproduced
     with a small script) and put on `PATH`.
  2. `certs/extract-cert` fails to link `ENGINE_*` symbols: this host's
     `-lcrypto` resolves to OpenSSL 4.1.1 (`libcrypto.so.4`), which removed
     the ENGINE APIs that kernel 6.6's host tool uses; they remain in the
     co-installed `libcrypto.so.3`. Workaround *Verified at target level*:
     `HOSTLDLIBS_extract-cert=/usr/lib/libcrypto.so.3` builds `certs/` cleanly.
  Any reproducible build recipe (NEXT_STEPS M-1) must therefore list `bc`
  and an OpenSSL-3-compatible `libcrypto` (or a newer kernel whose
  `extract-cert` no longer needs ENGINE) as prerequisites.
- `make ARCH=arm LLVM=1 HOSTLDLIBS_extract-cert=/usr/lib/libcrypto.so.3 zImage`
  with the locally built `bc` on `PATH` — **succeeded** (exit 0):
  `arch/arm/boot/zImage` is 11,543,040 bytes, SHA-256
  `325c479685272035c72a2c294fb445fc41e221fcbde6c00fcaa1026cc31db070`,
  banner `Linux version 6.6.0 (clang version 23.1.7, LLD 23.1.7)`. This is a
  `multi_v7_defconfig` host compile only — it contains no `bueller` board
  description and says nothing about booting this hardware. The recipe is
  captured in [`scripts/build-kernel.sh`](../../scripts/build-kernel.sh).

So: config + DTB compilation of mainline APQ8064 trees works on a plain
host today; full kernel compilation is one host tool away. Nothing here
implies the kernel *boots* this board — there is still no `bueller`
board description (G2) and no boot acceptance path (G1).

## Driver-gap summary for `bueller`

| Subsystem | Mainline state | `bueller` gap |
| --- | --- | --- |
| CPU clocks/power (Krait, SAW, PM8921) | DTSI nodes present | board enablement/regulators unknown |
| GPU Adreno 320.2 | MSM DRM + Freedreno GLES; firmware = a300 files (present upstream) | board DTS + OPP (fallback exists) |
| Display | MDP IOMMU + HDMI-TX-8960 + DSI nodes in DTSI | which path the board uses (presumably HDMI); panel/EDID handling unknown |
| USB host | `qcom,ci-hdrc` nodes | role/wiring (stock is ath6kl-over-USB + EHCI HSIC in config) — board-specific |
| eMMC | SDCC/`arm,pl18x` nodes | part identity unknown; node enablement expected routine |
| Ethernet | No DTSI node. Chip = Atheros **AR8152-B** PCIe (teardown/FCC-derived). Upstream `atl1c` carries AR8152 device IDs (Audit-verified grep, v6.6); upstream `alx` covers AR816x/AR817x instead — stock's downstream `alx.ko` spanned generations differently. Driver family exists upstream under `atl1c` | PCIe routing/clock enablement in board DTS unknown |
| Wi-Fi | Chip = AR6004 (in QCA6234XH module) over USB; upstream `ath6kl_usb` driver present (Audit-verified, v6.6). linux-firmware ships `ath6k/AR6004/hw1.2/` (`fw-2.bin`, `bdata.bin`) and `hw1.3/` (`fw-3.bin`, `bdata.bin`) — listings Audit-verified; mainline driver table includes USB `0x0cf3:0x9374` and AR6004 hw1.0–1.3 firmware macros (source grep, Audit-verified) | Board USB routing; which hw revision/firmware the QCA6234XH needs (driver board-ID logic) |
| Bluetooth | Chip = AR3002 (same module); stock transport is WCNSS/SMD (Android-era) | Mainline AR3002 support path (HCI USB/UART variants) to confirm; pairing protocol unknown |
| Audio | No simple APQ8064 ALSA path comparable to stock QDSP6 | Q6 firmware + codec chain unknown — hardest subsystem, as in stock |

## Reproduction

```bash
python3 scripts/audit_apq8064.py v6.6
# host build smoke test (needs: clang/lld, flex, bison, bc, dtc not needed - in-tree)
make -C linux-6.6 ARCH=arm LLVM=1 multi_v7_defconfig
make -C linux-6.6 ARCH=arm LLVM=1 qcom/qcom-apq8064-ifc6410.dtb
```
