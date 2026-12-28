# Board Wiring Evidence — `bueller` DTS Inputs

Evidence table for every wiring item a board DTS needs, built only from:
stock firmware inventory (ramdisk/`build.prop`/IKCONFIG/module lists),
teardown/FCC-derived chip IDs, upstream APQ8064 DTSI/pins, and reference
boards (ifc6410/flo — *their* values are never bueller evidence).
"DTS-safe" means: may be written into the DTS as a bueller fact today.
No values were invented for this table; the DTS skeleton is unchanged.

| Item | Current evidence | Source | Confidence | Safe in DTS? | Still unknown |
| --- | --- | --- | --- | --- | --- |
| eMMC (sdcc1) supplies | Controlller is sdcc1 (stock mounts `…/msm_sdcc.1/by-name/*`); `MMC_ARMMMCI` pl18x. **Voltages/rails: none found for bueller.** ifc6410 uses `pm8921_l5`/`pm8921_s4` — its own board | Stock fstab (inventory); kernel `MMC_ARMMMCI=y`; ifc6410.dts:286-288 | Controller [V]; supplies **Unknown** | Controller node `&sdcc1 {status}` only (already in skeleton); **supplies: no** | vmmc/vqmmc rails + voltages; eMMC part may vary by revision |
| HDMI supplies + HPD | HDMI-TX node + `pm8921_hdmi_switch` rail exist in DTSI; ifc6410 wires `core-vdda = <&pm8921_hdmi_switch>`, `hpd-gpios = tlmm 72` — reference-board wiring, not bueller's | DTSI hdmi/pmic sections; ifc6410.dts:137-154 | Nodes [V]; bueller wiring **Unknown** | Graph + `status` only; **hpd/supply values: no** | HPD gpio, core-vdda routing, cable-detect behaviour |
| PCIe (AR8152-B Ethernet) reset/power | Chip is PCIe AR8152-B [teardown/FCC]; DTSI `&pcie` = `qcom,pcie-apq8064`, 1 lane, clocks/resets defined; ifc6410 adds perst tlmm27 + 3 supplies + ext_3p3v (its board) | Teardown/DeviWiki; DTSI:1476+; ifc6410.dts:164-172 | Chip/node [R]/[V]; sequencing **Unknown** | Nothing beyond a commented TODO; **perst/supplies: no** | PERST# gpio, refclk source (Pericom PI6C557 exists on board [R] — routing unknown), regulator rails, link training specifics |
| UART / serial pins | 2014 wiki: debug UART 1.8 V, `console=ttyHSL2,115200,n8` [single-source community]. DTSI/pins provide `gsbi7_uart_2pins/4pins` labels; stock cmdline has no console= (uses `androidboot.*`) | freedreno wiki 2014; pins dtsi; stock boot.img cmdline (inventory) | Existence+params **Reported**; pins **Unknown** | **No** (labels exist, assignment to bueller pads unproven) | Which gsbi/UART bueller exposes, pin numbers, voltage on current revisions |
| Regulators (RPM/PM8921) | Drivers + PM8921 rail tables exist upstream; DTSI defines rails without voltages. ifc6410's full voltage table is its own board design | `qcom_rpm-regulator.c` (PM8921 tables); ifc6410.dts:194-273 | Framework [V]; bueller values **Unknown** | **No values** | Every rail voltage/always-on/boot-on assignment |
| GPIO assignments (general) | `PINCTRL_APQ8064` + SSBI-PMIC pinctrl drivers present [V]. No bueller pin list published in inspected sources; Amazon OSS kernel org has **no bueller/APQ8064 repo** (org listing checked 2026-12-28 — absence in that listing only) | Kernel tree; api.github.com org listing | Drivers [V]; assignments **Unknown** | **No** | All assignments (card-detect n/a — no SD slot; resets; enables) |
| LEDs | Stock ramdisk init drives `/sys/class/leds/bueller-error/*` and `bueller-status/*` — two LED devices exist with those names | Stock ramdisk `init.target.rc` (inventory) | Existence/names [V]; gpios **Unknown** | Names as TODO comment only; **gpios: no** | GPIO/MPP wiring, polarity, driver binding (PMIC LED vs GPIO) |
| USB external port | One USB 2.0 Type-A [V ports]; stock fstab mounts storage via `msm_hsusb_host` → usb1 OTG-as-host is the working hypothesis in the skeleton | Teardown ports; stock fstab.qcom | Port [V]; instance mapping **Reported/inferred** | `&usb1 host` as labelled placeholder (current skeleton) | Which ci-hdrc instance is wired out; HSIC for internal module (no mainline driver) |
| USB internal (QCA6234) | Module present [R]; stock loads `ath6kl_usb` as module; stock config had `USB_EHCI_MSM_HSIC` [V config] | Teardown/FCC; stock IKCONFIG + modules | Module/driver [V]; bus **Unknown** | No DTS node (USB device discovery) | HSIC vs USB-host wiring; mainline has no HSIC host driver |
| Ethernet MAC provisioning | Stock `set_eth_mac.sh` loads `alx.ko` with MAC hi/lo params; `init_eth_mac` service exists | Stock ramdisk (inventory) | Mechanism [V]; source of MAC (persist?) **Unknown** | No DTS property | Where mainline should get MAC (DT `mac-address` would need a source) |
| Audio (Q6 + DIT4192/optical) | TOSLINK DIT4192 chip [R]; stock `q6.*` firmware + `audio.primary.mpq8064` HAL [V]; `wcd9310` firmware ships in stock image but analog codec population unproven (no analog jack on device) | Teardown; stock image listings | Digital path [R]; codec **Unknown** | **No** | Q6 firmware loading under mainline (no machine driver), codec presence |
| Bluetooth/Wi-Fi combo | QCA6234XH = AR6004 (USB Wi-Fi) + AR3002 (BT 4.0) [R]; stock BT transport WCNSS/SMD, `ar3k/1020201` patch files, per-unit `softmac.bin` symlink into persist [V] | Teardown/FCC; stock image | Chips [R]; stock mechanisms [V] | No DTS nodes (discovered devices) | Mainline AR3002 transport; softmac/bdata provisioning |
| Memory | 2 GiB [V]; base `0x80000000` consistent with stock boot.img addresses [I/V-analysis] | Amazon Help; boot.img header | Size [V]; base [I] | **Yes** (already in skeleton, labelled) | Reserved-memory regions (ramoops etc. — flo has one; bueller unknown) |
| Reserved memory / ramoops | flo template defines ramoops@0x88d00000 (build-specific); nothing bueller-specific found | flo.dts (template only) | **Unknown** for bueller | **No** | Any reserved regions bueller's bootloader expects |

## Summary for G2

Safe today: memory size/base, SoC node enablement, HDMI graph shape,
sdcc1/usb1 placeholders (labelled). Everything electrical — supplies,
voltages, pins, resets — is **Unknown** for bueller. The single most
valuable future source would be an Amazon-published bueller board file;
the Amazon-OSS-Kernels GitHub org (checked 2026-12-28) contains no
APQ8064/bueller kernel. Until primary wiring evidence exists, the DTS
must stay a skeleton: compiling is not wiring knowledge.

## Sources

| Source | Publisher / type | Accessed | Tier |
| --- | --- | --- | --- |
| Stock 5.2.7.4 package inventory (ramdisk, build.prop, IKCONFIG, modules) | Primary artifact, this repo | 2026-12-28 | Primary |
| iFixit Fire TV teardown + DeviWiki CL1130 (FCC-derived) | Teardown publication / FCC compilation | 2026-12-28 | Secondary ([R] chips) |
| Linux v6.6 DTSI + pins + ifc6410/flo board files | Linux kernel (local tree) | 2026-12-28 | Primary for SoC/templates; **not** bueller evidence |
| GitHub API org listing `Amazon-OSS-Kernels` | GitHub API | 2026-12-28 | Primary (absence in that listing only) |
| freedreno wiki Fire TV page (2014) | Community wiki | 2026-12-28 | Secondary (UART lead) |
