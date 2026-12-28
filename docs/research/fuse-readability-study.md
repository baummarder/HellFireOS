# Fuse-Readability Study — APQ8064/`bueller` (Paper Study)

Strictly documentary (2026-12-28). No device access, no register access,
no fuse reads/writes, no procedures. Question: **is there an established,
safe, read-only way to learn a bueller unit's fuse/rollback state?**
Short answer: **No — not established.** Details and evidence below.

## What is publicly documented (Verified from primary sources)

- **QFPROM exists on APQ8064 and is upstream-documented.** The mainline
  DT binding (`qcom,qfprom.yaml`, Linux v6.6 tree) lists
  `qcom,apq8064-qfprom`; the APQ8064 DTSI defines
  `qfprom@700000` (`reg = <0x700000 0x1000>`) with named nvmem cells for
  TSENS calibration (`calib@404`, `backup_calib@414`, …). The mainline
  `qfprom` nvmem driver implements reads for this block.
  → *Verified*: the hardware block, its address window, and calibration
  cells are documented upstream. This is about *sensor calibration data*,
  not security state.
- **QFPROM region model (binding text).** The binding describes up to
  four regions — corrected, raw, config, and *security control* — and
  notes read-only-OS images expose only the corrected region; clocks/
  supplies are required *if writable from the OS*. → *Verified* as
  upstream binding semantics (generic across listed SoCs).
- **Qualcomm secure-boot fuse concepts (modern platforms).** Qualcomm's
  current secure-boot guides (located by search 2026-12-28; direct fetch
  returned no content, **not inspected**) describe QFPROM fuses holding
  the root-certificate hash and anti-rollback fuses, with irreversible
  programming warnings. Independent research (Quarkslab 2019, summarising
  Qualcomm's overview) describes the same root-hash-in-fuses design for
  the chain generally. → *Reported/secondary* for APQ8064-era specifics.
- **Stock bueller TZ contains rollback machinery.** `tz.mbn` strings
  (`tzbsp_rollback_blow_tzapp_version`, `failsafe_image_max_version`)
  — *Verified presence* in the official package. Which counters/fuses
  they consult on this device: *Unknown*.

## What is merely reported for bueller specifically

- Stock 51.1.4.1+ burns an eFuse via a kernel service when an older
  bootloader is used, permanently blocking downgrade — *Reported*
  (2014–2015 AFTVnews/SlashGear/XDA + toolkit summary). No Amazon or
  hardware primary source in this repository; which fuse, what value,
  and whether stock exposes a reader are all *Unknown*.
- 51.1.4.0 named last downgradable build (two variants) — *Reported*.

## Fuse state ≠ bootloader policy ≠ boot acceptance

Three distinct things, routinely conflated in community discussion:

1. **Fuse state** — physical bits in QFPROM (root-key hash, version
   counters, config bits). Immutable once blown; content mostly
   undocumented per-bit for APQ8064.
2. **Bootloader policy** — what SBL/TZ/aboot *decide* to check
   (signatures, version numbers) given that state. Pure software policy;
   bueller's exact checks are *Unknown* (strings only).
3. **Boot acceptance** — the observable outcome for a given image =
   fusion of (1) and (2) plus chain integrity. No custom-image
   acceptance has ever been established for current bueller units.

Knowing (1) exists (a register block with a driver) implies nothing
about (2) or (3).

## Why “a driver and register address exist” does not imply safe readability

- **Permission mediation is not documented for bueller.** Mainline's
  qfprom driver targets DT-booted systems where the OS may read cells
  the DTS exposes. Stock bueller runs a 3.4 kernel with board-file +
  SELinux policy; whether QFPROM security-region reads are exposed,
  filtered, or mediated by TZ on stock is *Unknown*. Generic Qualcomm
  designs gate secure peripherals behind XPU/TZ controls (independent
  research on other SoCs — *Reported*, applicability *Hypothesis*).
- **Cell semantics are undocumented.** Beyond TSENS calibration cells
  named in the DTSI, which offsets (if any) encode rollback versions or
  secure-boot config on APQ8064 is not publicly documented in the
  sources inspected. Guessing offsets is exactly the failure mode this
  study exists to prevent.
- **Read mechanisms can have side conditions.** The binding itself
  distinguishes read-only-OS vs writable configurations (clocks,
  supplies). Assuming a plain MMIO read is side-effect-free on stock
  firmware is *Unverified*.
- **Any on-device read is an experiment.** It requires device access
  under an unknown stock policy — outside this phase's rules and gated
  in [BOOT_SAFETY_GATES.md](BOOT_SAFETY_GATES.md) G1/G3 regardless of
  how “read-only” it sounds.

## Safety assessment

- **Established safe:** paper study (this document); upstream driver/
  binding/DTSI reading; stock-string inventory.
- **Not established:** any method to read bueller fuse state safely;
  any mapping from fuse bits to acceptance decisions; any claim that
  current units retain a non-fused state.
- **Conclusion: fuse readability for bueller is NOT established.**
  Gate G1 therefore cannot be passed, and no fuse-related device
  interaction is authorised by this research. The honest status for
  "which units are fused" remains *Unknown* until primary documentation
  or an authorised, separately-gated read-only inventory says otherwise.

## Sources

| Source | Publisher / type | Accessed | Supports | Tier |
| --- | --- | --- | --- | --- |
| Linux v6.6 `Documentation/devicetree/bindings/nvmem/qcom,qfprom.yaml` | Linux kernel (local tree) | 2026-12-28 | apq8064-qfprom compatible; region model; writable-vs-readonly clauses | Primary |
| Linux v6.6 `arch/arm/boot/dts/qcom/qcom-apq8064.dtsi` (qfprom node) | Linux kernel (local tree) | 2026-12-28 | Address window, TSENS calibration cells | Primary |
| Linux v6.6 `drivers/nvmem/qfprom.c` | Linux kernel (local tree) | 2026-12-28 | Mainline read path exists for documented cells | Primary |
| Official 5.2.7.4 package (`tz.mbn` strings) | Primary artifact | 2026-12-28 | Rollback machinery presence | Primary (artifact) |
| Quarkslab (2019) Qualcomm secure-boot analysis | Independent research (blog.quarkslab.com) | 2026-12-28 | Root-hash-in-fuses concept; XPU gating on other SoCs | Secondary |
| Qualcomm secure-boot guides (docs.qualcomm.com) | Vendor | Located 2026-12-28, fetch empty | Modern-platform fuse concepts (snippet-level only) | Primary but **not inspected** |
| AFTVnews/SlashGear/XDA 2014–15 via boot-process.md | Community/press | earlier passes | 51.1.4.1 eFuse downgrade barrier | Secondary |
