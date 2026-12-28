# Boot Safety Gates — G1 / G2 / G3

Mandatory preconditions for any future on-device work. Assessed
2026-12-28 from repository evidence only. **All three gates: NOT PASSED.**
A host-compiled kernel/DTB is not evidence for any gate.

## G1 — Boot acceptance

*Question: is there a primary-evidence-backed understanding of whether/how
custom code could be accepted by the stock boot chain on defined units?*

- **Status: NOT PASSED.**
- Verified evidence: stage images present in official package (SBL1/2/3,
  TZ, RPM, aboot); aboot contains RSA-verification code path (string);
  boot.img is unsigned v0 format; TZ contains rollback machinery
  (strings); package signing is a separate layer (Lab126 cert).
  ([boot-chain-acceptance.md](boot-chain-acceptance.md),
  [signing-safety-case.md](signing-safety-case.md))
- Missing evidence: per-stage verification policy on bueller; any
  custom-image acceptance path; recovery image keys/behaviour; per-unit
  trust state; safe unit classification method.
- Blocking questions: Does aboot verify boot.img signatures, against
  which key, in this build? What do TZ rollback counters compare
  against? Can generation/fuse state be classified without altering it?
- **Pass conditions:** primary-source documentation (vendor/Amazon) or
  artefact proof establishing the acceptance mechanism for a *defined*
  unit population, reviewed against the fuse study. Community reports
  and string presence alone can never pass G1.

## G2 — Board wiring

*Question: is the physical board described well enough that a DTS would
be engineering from evidence, not invention?*

- **Status: NOT PASSED.**
- Verified evidence: chip inventory (QCA6234XH/AR6004+AR3002, AR8152-B,
  DIT4192, Toshiba eMMC, Samsung RAM — teardown/FCC-derived); memory
  2 GiB; stock driver families (ath6kl_usb, alx, FB_MSM/HDMI, QDSP6).
  ([board-wiring-evidence.md](board-wiring-evidence.md))
- Missing evidence: eMMC/HDMI/PCIe supplies and sequencing, all GPIO/
  pinmux assignments, regulator voltages, LED wiring, serial pinout,
  reserved-memory map, board-revision deltas.
- Blocking questions: Which rails power sdcc1/HDMI/PCIe? Which pins are
  HPD/PERST/LED/UART on bueller (not ifc6410)?
- **Pass conditions:** primary board evidence (Amazon-published board
  source, vendor docs, or authorised read-only hardware inspection)
  covering every DTS-enabled node; each DTS value traceable to it.
  Reference-board copying does not pass G2.

## G3 — Safety & test readiness

*Question: is any future device interaction scoped, authorised, and
recoverable — on paper, before hardware is touched?*

- **Status: NOT PASSED** (process compliant so far: all work to date is
  off-device; see below — but no test scope is authorised yet).
- Verified evidence: project safety rule (no flashing instructions
  before primary-source answers) held since repo creation; firmware
  originals preserved immutable with provenance; build artifacts
  host-only.
- Missing evidence: sacrificial-unit identification/recruitment;
  executed recovery plan (G3 checklist from NEXT_STEPS S-6 exists only
  as design); named authorisation for each future tier; rollback
  rehearsal on non-critical hardware.
- Blocking questions: Which physical unit, owned by whom, with what
  loss tolerance? What is the tested way back to stock for it?
- **Pass conditions:** written, approved test plan naming unit,
  read-only scope per tier, stop conditions, recovery evidence, and
  explicit owner authorisation — approved *before* G1-dependent steps
  are even proposed. Tier-0 read-only inventory (getprop/partitions)
  still needs this paperwork plus a unit; it is not pre-authorised by
  this document.

## Standing rules (all gates)

- Off-device/paper research needs no gate approval and stays the default.
- No gate may be marked passed on community reports, string presence,
  successful compilation, or analogy to other boards/SoCs.
- HellFireOS (Android) and HellFireCFW (Linux) share these gates for
  hardware/boot questions; passing a gate for one project does not
  merge their userspaces or boot integrations.
