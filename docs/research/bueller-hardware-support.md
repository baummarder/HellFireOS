# Bueller Hardware Support Matrix — Mainline v6.6

Phase-2 driver audit against the pinned v6.6 tree and the Bueller config
fragment (`configs/bueller.config`). "Compiles" below means the driver
object was produced by the Bueller `zImage` build on this host — it is
**not** evidence the hardware works. Evidence tiers as elsewhere:
[V] verified, [R] reported, [U] unknown. Stock-side facts come from the
official 5.2.7.4 package ([firmware inventory](firmware-5.2.7.4-inventory.md));
chip IDs from teardown/FCC-derived listings ([device profile](../device/bueller.md)).

| Component (bueller evidence) | Mainline driver (v6.6) | Exists? | Kconfig | Compiles in bueller build? | Platform integration still needed | Remaining unknowns |
| --- | --- | --- | --- | --- | --- | --- |
| APQ8064 SoC, Krait, MMCC/GCC clocks [V] | clk-qcom (`MSM_GCC_8960`, mmcc-msm8960) | yes | baseline `y` | yes (baseline) | none for clocks | — |
| PM8921 PMIC, RPM regulators [V] | `qcom_rpm-regulator` (PM8921 rail tables in driver), `MFD_PM8XXX` | yes | baseline `y` | yes (baseline) | **board regulator voltages in DTS** | bueller rail map/voltages [U] |
| eMMC (Toshiba THGBM5G6A2JBAIR, teardown unit) [R] | mmci `arm,pl18x` (`MMC_ARMMMCI=y`) | yes | baseline `y` | yes (baseline) | sdcc1 supplies in DTS | supply rails/voltages [U]; part may vary by revision [U] |
| USB external port (1× Type-A) [V] | chipidea ci-hdrc (`USB_CHIPIDEA`) | yes | baseline `y` | yes (baseline) | `&usb1` host enabled in skeleton | instance mapping [U] |
| USB HSIC (stock `USB_EHCI_MSM_HSIC`) [V in stock config] | **none** — no MSM HSIC host driver in `drivers/usb/host` | **no** | — | n/a | would need new/out-of-tree driver or proof the module is on a standard host | which bus QCA6234 actually hangs off [U] |
| Wi-Fi AR6004 in QCA6234XH, USB 0cf3:9374 [R] | `ath6kl_usb` (table has 0cf3:9374; AR6004 hw1.0–1.3 fw macros) | yes | `ATH6KL=y`, `ATH6KL_USB=y` (fragment) | yes — `usb.o` (13,752 B) in bueller build | none in DTS (USB device); userspace must supply firmware (below) | hw revision: stock image census (Phase 5) — hw3.0 holds the only regular payload (`fw.ram.bin` 59,008 B + `bdata.bin_usb`); hw1.3 entries are symlinks to nonexistent `*_usb` files in-image; linux-firmware hw1.2/hw1.3 dirs verified present. Which hw dir the driver selects on bueller hardware: **Unknown**. Stock `softmac.bin` is a per-unit symlink into `/persist/data/macaddr/` [V] — MAC provisioning story needed |
| Ethernet AR8152-B PCIe [R] | `atl1c` (AR8152 IDs in chip table) | yes | `ATL1C=y`, `PCIE_QCOM=y` (fragment; depends PCI) | yes — `atl1c_main.o` (36,660 B) and `pcie-qcom.o` in bueller build | PCIe node enable + perst/supplies/clock in DTS | routing/clock wiring [U]. Note upstream `alx` ≠ this chip (AR816x/17x) |
| GPU Adreno 320.2 (`qcom,adreno-320.2` in DTSI) [V] | MSM DRM (`DRM_MSM`) + Freedreno GLES userspace; firmware `a300_pm4.fw`/`a300_pfp.fw` | yes | fragment promotes `DRM_MSM=y` (baseline `m` skips these objects in `zImage` builds — Phase-1 finding) | yes — `a3xx_gpu.o` in bueller build | `&gpu okay` in DTS; OPP optional (driver 450 MHz fallback) | KGSL has **no mainline driver** by design — DRM is the path, not a gap |
| Display HDMI (Type-A, HDCP) [V] | MSM HDMI (`hdmi_phy_8960`/`hdmi_pll_8960` present), `DRM_MSM_HDMI_HDCP` default y | yes | `DRM_MSM=y` + `DRM_MSM_HDMI=y` (fragment/restated) | yes — `hdmi.o` in bueller build | connector graph in DTS; HPD/supplies TODO | HDCP policy expectations [U] |
| HDMI-CEC (stock: kernel panel CEC + `hdmi_cec.msm8960` HAL) [V] | **none in 6.6 MSM HDMI** (no cec file/code in `drivers/gpu/drm/msm/hdmi/`) | **no** | — | n/a | would need CEC adapter work in MSM HDMI driver | pin wiring [U] |
| Audio QDSP6 + HDMI/TOSLINK (TI DIT4192) [R] | **no APQ8064 machine driver** in `sound/soc/qcom`; `qcom,apr` in `drivers/soc/qcom/apr.c` is glink-era (newer SoCs) | **no (machine)** | — | n/a | new machine glue over legacy APR/Q6 + codec chain | Q6 firmware (`q6.*` in stock image [V]), analog codec population (WCD9310 fw ships in stock image but likely generic [U]) |
| Bluetooth AR3002 (BT 4.0) [R] | `BT_HCIUART_ATH3K` = AR300x *serial* dongles (wrong transport); `BT_QCOMSMD` needs RPMSG+WCNSS_CTRL (newer SoCs) | **no usable path verified** | none enabled | n/a | transport investigation (stock: WCNSS-SMD + `ar3k/1020201` patch files [V from stock image]) | everything past chip ID [U] |
| GPIO/pinctrl | `PINCTRL_APQ8064=y`, `PINCTRL_QCOM_SSBI_PMIC=y` | yes | baseline `y` | yes (baseline) | pin assignments per device | all board pin assignments [U] |
| I2C (GSBI QUP) | `I2C_QUP=y` | yes | baseline `y` | yes (baseline) | client nodes (unknown devices) | which clients exist [U] |
| SPI (GSBI QUP) | `SPI_QUP=m` | yes | baseline `m` | module (not in zImage) | client nodes | clients [U] |
| Thermal | `QCOM_TSENS=y` (tsens nodes in DTSI) | yes | baseline `y` | yes (baseline) | trip tuning | thermal zones for bueller [U] |
| Input (remote) | BT HID once BT works; EVDEV in baseline | partial | baseline | baseline objects | BT transport (above) | local buttons/IR: none documented [U] |
| LEDs (bueller-error/status in stock ramdisk) [V] | pm8921-gpio LEDs exist generically | yes | baseline | baseline | gpio assignment | LED gpios [U] |

## Config conclusions (Phase 2)

- Fragment delta vs `multi_v7_defconfig` is exactly five additions plus
  CFG80211 promotion (measured diff in [bringup](bueller-kernel-bringup.md));
  baseline intentionally untouched.
- Built-in vs module: ath6kl/atl1c/pcie-qcom are `y`. `DRM_MSM` was
  promoted `m→y` in Phase 2 after Phase-1 evidence showed the `zImage`
  target silently skips MSM/Adreno/HDMI objects under `=m` (and
  `QCOM_OCMEM`/`QCOM_COMMAND_DB` `=m` capped the promotion via `|| =n`
  deps — both disabled in the fragment; neither exists on APQ8064).
  Display no longer depends on module plumbing at boot-image time.
- Deliberately not enabled, with reasons in-tree: BT transports (wrong/
  inapplicable), audio machine (absent), HSIC (absent), KGSL (upstream
  replaced by MSM DRM).

## DTS conclusions (Phase 2)

Skeleton unchanged in enablement; TODO comments now cite exact upstream
labels (`&pcie` = `qcom,pcie-apq8064` at `pci@1b500000`; serial pins
`gsbi7_uart_2pins`/`4pins` in `qcom-apq8064-pins.dtsi`) so the remaining
work is filling values, not discovering node names. No values invented.

Companion: [kernel bring-up](bueller-kernel-bringup.md) (builds/results),
[development status](DEVELOPMENT_STATUS.md).
