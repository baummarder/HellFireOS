# Next Steps — Prioritised Development Plan for HellFireOS

Evidence-based plan following the [technical audit](DEVELOPMENT_STATUS.md)
(2026-12-28, repository commit `54903b2`). Ordering principle: **measurable
evidence before implementation; off-device and read-only work before any
on-device work; no flashing, unlocking, downgrading, or repartitioning
experiments until the boot gates below are met from primary sources.** The
existing repository safety rule stands: wrong guesses about eFuses brick
devices permanently.

Task types: Research, Documentation, Tooling, Implementation.
Difficulty: Low / Medium / High.

## Status update — 2026-12-28 autonomous execution

Executed off-device on 2026-12-28 (scripts under `scripts/`, results in the
linked documents):

- **I-1 Done** — official 5.2.7.4 package inventoried (hashes, Lab126
  certificate, partition images, block-OTA reconstruction):
  [firmware inventory](firmware-5.2.7.4-inventory.md).
- **S-1 Done** — stock kernel identified from `boot.img`/IKCONFIG:
  Linux 3.4.0-perf, `CONFIG_MACH_APQ8064_BUELLER=y`, ATAG-based, **no stock
  DTB exists**. S-4 is revised accordingly: a board skeleton must be derived
  from config + mainline board templates + chip identification, not from a
  stock DTB.
- **I-2 Done** — mainline v6.6 driver/board audit, incl. settled A320
  firmware mapping (`a300_pm4.fw`/`a300_pfp.fw`):
  [mainline audit](apq8064-mainline-audit.md).
- **I-6 Done (checker)** — `scripts/check-docs.py` added and run against the
  tree (link/format check); labelling sub-tiers remain guidance for new writing.
- **M-1 Host recipe verified** — `scripts/build-kernel.sh` (pinned v6.6):
  `multi_v7_defconfig`, APQ8064 DTB and full `zImage` all build with host
  clang/LLVM on this machine (zImage 11,543,040 bytes, banner verified).
  Two host prerequisites discovered: `bc(1)` (built locally into `/tmp` for
  the audit) and an OpenSSL-3 `libcrypto` for `certs/extract-cert` on
  OpenSSL-4 hosts (see audit doc). Remaining M-1 work: clean-environment
  reproducibility run of the script as committed.
- **Phase 1 Bueller kernel (2026-12-28)** — Bueller-targeted configuration
  and DTS skeleton implemented and host-compiled: `configs/bueller.config`
  (measured delta over baseline: ATH6KL/ATH6KL_USB/ATL1C/PCIE_QCOM + CFG80211
  promotion), `dts/qcom-apq8064-bueller.dts` (34,037-byte DTB, compiles;
  board wiring for supplies/pins/PCIe/serial deliberately TODO), modes in
  `scripts/build-kernel.sh`. Full write-up: [kernel bring-up](bueller-kernel-bringup.md).
  This advances S-4 from "sketch" to compiled skeleton; G1/G2/G3 unchanged.
  Phase-2 follow-up same day: `DRM_MSM` promoted to `y` (with
  `QCOM_OCMEM`/`QCOM_COMMAND_DB` disabled) after the `=m` object-skip was
  verified; Bueller `zImage` rebuild succeeded cleanly (12,222,976 B).
  Permanent workspace established at `~/Development/HellFire/` (sources,
  builds, artifacts, firmware with provenance README+JSON, downloads,
  logs); `/tmp` originals retained pending later cleanup.
  Per-component audit: [hardware support](bueller-hardware-support.md).
- **Phase 3 boot-safety paper studies (2026-12-28)** — S-2/S-3 executed as
  documentary research: [boot chain & acceptance](boot-chain-acceptance.md),
  [signing safety case](signing-safety-case.md) (integrity/authenticity/
  acceptance/trust-state separated; package signature verification still
  not performed), [fuse-readability study](fuse-readability-study.md)
  (conclusion: no safe bueller fuse read established),
  [board-wiring evidence](board-wiring-evidence.md) (all electrical wiring
  Unknown; Amazon OSS org has no bueller kernel), and
  [boot safety gates](BOOT_SAFETY_GATES.md) — **G1/G2/G3 all NOT PASSED**.
  No device work is authorised by these studies.
- **Phase 4 system architecture (2026-12-28, design only)** — six documents
  under `docs/architecture/`: [system overview](../architecture/system-overview.md),
  [HellFireOS/Android](../architecture/hellfireos-android-architecture.md),
  [HellFireCFW/Linux](../architecture/hellfirecfw-linux-architecture.md)
  (Debian armhf vs Arch Linux ARM vs minimal rootfs compared),
  [shared hardware](../architecture/shared-hardware-foundation.md),
  [kernel interface strategy](../architecture/kernel-interface-strategy.md)
  (proposals P1–P4 documented, none applied),
  [build infrastructure](../architecture/build-infrastructure.md)
  (permanent workspace + reserved `android/`/`rootfs/` roots).
  Next milestones remain gated: blob manifest (host-only), clean-env
  build-script rerun, then G1/G2/G3-gated device steps.
- **Phase 5 host feasibility (2026-12-28)** — vendor-blob inventory
  (248 components), kernel reproducibility analysis, and Debian armhf
  package-census tooling were completed as host-only investigations.
  The initial Debian size totals (A 111.8 MiB / B 152.5 MiB) are now
  **withdrawn**: the first parser version missed folded dependency
  continuation lines and its simplified resolver was not APT-equivalent.
  The parser has been corrected and unit-tested; rerun against the archived
  index and compare with debootstrap/mmdebstrap before publishing new totals.
  See [Debian census and validation limits](debian-armhf-rootfs-census.md).
  The internal Phase-5 label is distinct from Roadmap Stage 5 (device boot
  experiments). G1/G2/G3 remain NOT PASSED.
- **S-2 Partially done** — signing artefacts inventoried (package cert,
  `otacert`, RSA strings in `aboot`, TZ rollback strings, `51.1.`
  force-verify cookie observation); acceptance-path conclusion still open.
- **I-4 Done** — peripheral chips identified from teardown + FCC-derived listings:
  QCA6234XH (AR6004 Wi-Fi 802.11a/b/g/n 2×2 + AR3002 Bluetooth 4.0), AR8152-B Ethernet,
  TI DIT4192 audio, Toshiba eMMC, Samsung RAM (see device profile). Wi-Fi/Bluetooth
  conflicts resolved; direct FCC-exhibit reading still optional.
- **I-5 Design done** — read-only sacrificial-unit inventory protocol written
  (Tier 0 no-root / Tier 1 gated temp-root reads, stop conditions):
  [protocol](read-only-inventory-protocol.md). Execution still needs a unit.
- **M-1 Tooling added** — `scripts/build-kernel.sh` encodes the verified host
  recipe (pinned tarball, clang/LLVM, bc + OpenSSL-3 prerequisites).
- **I-3 Partially done** — toolkit `docs/amazon-audit.md` located/read (package
  keep/remove boundary); freedreno 3.4 `bueller_rob_defconfig` read (DRM_MSM
  + built-in ATH6KL_USB orientation). Remaining: apq8064-mainline/codeberg
  trees at pinned commits, current pmaports device-package location, wiki
  "Booting" re-check.
- Not started (unchanged):
  I-5 protocol execution (needs sacrificial unit), S-3/S-5/S-6, M-2 device
  stages, M-3, L-1…L-3. Gates G1/G2/G3 remain unmet.

## Decision gates (blockers, in order)

- **G1 — Boot acceptance.** A primary-source-backed statement of whether
  and how non-stock code can be accepted by the boot chain on units of a
  defined generation, including how a unit's generation/fuse state is
  identified **without altering it**. No boot experiments before G1.
- **G2 — Board description.** Stock DTB/kernel extraction plus chip
  identities sufficient to write a board DTS that enables the right nodes.
  No kernel bring-up targets hardware before G2 (host compiles may proceed).
- **G3 — Recovery guarantee.** Original firmware for a test unit is backed
  up, hashed, and restorable by a documented path that cannot strand the
  unit. No on-device writes before G3, even after G1.

Architecture selection (stock-based / Android-based / mainline Linux — see
the comparison in [DEVELOPMENT_STATUS.md](DEVELOPMENT_STATUS.md) §E) happens
**after G1 evidence**, not before.

## 1. Immediate next steps (no device risk; start here)

### I-1. Inventory the official Fire OS 5.2.7.4 update package (static)

- **Objective:** Download the official 1st-generation update package from
  Amazon's software-update table; record its SHA-256, size, signing
  certificates (`META-INF`), and full file inventory (partition images and
  their sizes) without installing anything.
- **Why it matters:** It is the only primary-source firmware artefact
  obtainable without hardware, and it informs G1 (signatures), the
  partition layout on the final stock build (§B), and S-1 below.
- **Existing evidence:** Toolkit `compatibility.md` cites Amazon's table
  listing 5.2.7.4 as latest for 1st gen (*Reported*; page Audit-probed,
  package not yet fetched/inventoried by this project).
- **Work:** Fetch package to a quarantine directory outside the repo;
  `sha256sum`, `unzip -l`, certificate extraction (`openssl`/`apksigner`
  style inspection), per-file size/type table. Publish **findings and
  hashes only** — never redistribute Amazon firmware.
- **Expected result:** A committed inventory note (method + hashes +
  inventory table) that any later stock analysis can cite.
- **Dependencies:** None. **Difficulty:** Low organisation / Medium care
  with provenance. **Type:** Research + Tooling.

### I-2. Mainline driver and board-template audit (host-only)

- **Objective:** Produce a subsystem matrix for APQ8064 in a pinned
  mainline version: which drivers exist for CPU/PMIC, GPU (incl. exact
  firmware filenames the MSM driver requests for `adreno-320.2`), display
  (MDP/HDMI/DSI), USB, SDCC, Q6 audio, and what the flo/yuga/qs600/ifc6410
  board DTS files enable as templates.
- **Why it matters:** Converts "mainline support surveyed" into a
  checkable gap list, and settles the a300-vs-a320 firmware question from
  driver source rather than guessing.
- **Existing evidence:** DTSI and board files Audit-verified for v6.6
  (DEVELOPMENT_STATUS §C); Mesa GLES/Turnip split Verified; `a300` firmware
  present, `a320_pfp` absent in linux-firmware.
- **Work:** Grep driver sources for `qcom,adreno-320` firmware naming and
  compatible strings; cross-check DTSI nodes against `drivers/`; diff the
  four board DTS files for enablement patterns. Host compile of an
  unmodified mainline APQ8064 defconfig as a smoke test is in scope here.
- **Expected result:** Driver-gap matrix committed under `docs/research/`
  with exact file/line references per claim.
- **Dependencies:** None (toolchain needed only for the optional smoke
  compile; see M-1). **Difficulty:** Medium. **Type:** Research.

### I-3. Community-tree audit (read-only)

- **Objective:** Characterise every live `bueller`/APQ8064 code lead:
  `freedreno/kernel-msm@firetv-drm` (Linux 3.4.0, Audit-verified reachable),
  the postmarketOS→Nura `apq8064-mainline` lineage and shared kernel
  branch, current pmaports device-package location for `amazon-bueller`,
  and the toolkit's remaining docs (`docs/amazon-audit.md`,
  `packages/aggressive.txt`).
- **Why it matters:** The November 2025 removal of postmarketOS's APQ8064
  fork kernel changed where the useful code lives; stale pointers waste
  months. The toolkit's package audit is also the best existing map of the
  stock userspace coupling.
- **Existing evidence:** Blog post and branch reachability Audit-verified;
  pmaports package path currently *Unknown* (candidate paths 404'd);
  wiki re-fetch blocked by bot challenge.
- **Work:** Clone (read-only, outside the repo) at pinned commits; record
  commit hashes, kernel versions, config deltas vs. mainline, and licence
  files. Re-check the wiki "Booting" status from a browser or a secondary
  mirror and record date/method honestly.
- **Expected result:** Dated lead inventory with pinned hashes; dead links
  in `third-party-tools.md` corrected.
- **Dependencies:** None. **Difficulty:** Low–Medium.
  **Type:** Research + Documentation.

### I-4. Primary hardware identification (FCC/teardown sources)

- **Objective:** Identify `bueller` external chips — Wi-Fi, Bluetooth,
  Ethernet, audio codec — and any board-revision evidence from FCC filings
  for model `CL1130`, teardown photography, and Amazon specifications.
- **Why it matters:** Chip identity decides driver availability for all
  three architecture options and resolves the Bluetooth/Wi-Fi generation
  conflicts flagged in the audit (§A).
- **Existing evidence:** Only aggregated Wikipedia text, which mixes
  generations (Audit finding).
- **Work:** FCC ID search and filing exhibits (internal photos/labels),
  reputable teardowns; record chip part numbers with source URLs and
  dates; mark anything photo-only as *Reported*.
- **Expected result:** Component list added to the device profile, each
  with primary-source citations; Bluetooth/Wi-Fi entries either resolved
  or explicitly left Conflicting with the best evidence stated.
- **Dependencies:** None. **Difficulty:** Low. **Type:** Research.

### I-5. Design a read-only sacrificial-unit inventory protocol

- **Objective:** Write the protocol (not yet execute experiments): unit
  eligibility criteria, stability requirements, and the exact read-only
  command set — `adb shell getprop`, `/proc/partitions`, `/proc/mounts`,
  `df`, block-device-by-name listing — to confirm/refute the 2014 GPT
  table and capture build/bootloader identifiers on a 5.2.7.4 unit.
  Explicitly no writes, no temp-root exploitation beyond what the toolkit
  already documents, and no `reboot edl`/fastboot probing until G1/G3.
- **Why it matters:** The 2014 partition table is currently single-unit
  Reported; a read-only capture on a sacrificial unit is the cheapest
  ground truth available and de-risks every later step.
- **Existing evidence:** Toolkit tested-build table and boundaries
  (Audit-read); 2014 GPT listing (freedreno wiki).
- **Work:** Protocol document under `docs/`; checklist for what evidence
  would raise each §B claim from *Reported* to *Verified (own hardware)*.
- **Expected result:** Approved protocol ready to run when a sacrificial
  unit is available. Execution itself is gated (see §3).
- **Dependencies:** Protocol: none. Execution: a sacrificial unit the
  owner can afford to lose to the *already-documented* toolkit boundaries.
  **Difficulty:** Low (design). **Type:** Documentation + Tooling.

### I-6. Evidence hygiene: labelling and repo checks

- **Objective:** Split **Verified** into primary (manufacturer/kernel
  source) vs. secondary (Wikipedia, single-unit toolkit statements) in
  new writing; add a small internal-link/format checker script that can
  run locally (the audit's python check is the prototype: 30/30 links OK).
- **Why it matters:** The audit found the single-label scheme already
  caused one overstated claim (Wi-Fi ac) and one stale roadmap status.
  Cheap automation prevents recurrence.
- **Existing evidence:** Audit findings list (DEVELOPMENT_STATUS).
- **Work:** Checker script + short contributor note; apply the sub-labels
  opportunistically, not as a big-bang rewrite.
- **Expected result:** `scripts/check-docs` (or equivalent) exit 0 on a
  clean tree; future claims carry provenance tier by habit.
- **Dependencies:** None. **Difficulty:** Low. **Type:** Tooling.

## 2. Short-term research (still no on-device writes)

### S-1. Stock kernel and DTB extraction analysis

- **Objective:** From the `boot.img` obtained in I-1: kernel version
  string, config (`IKCONFIG`/extracted config), kernel command line,
  appended DTB/DTBO presence and contents (board compatibles, enabled
  nodes, memory map).
- **Why it matters:** Settles the currently *Unknown* stock kernel
  identity and — if a stock DTB exists — provides the board description
  needed for G2 without touching hardware.
- **Existing evidence:** None in-repo; this is the measurement that
  replaces the 3.4-era *Hypothesis*.
- **Work:** Standard boot-image unpacking on the host; publish extracted
  metadata (strings, DTB-as-text via `dtc` where licensable to quote —
  metadata and facts, not redistributed blobs).
- **Expected result:** Stock kernel fact sheet; draft board-node inventory
  feeding S-4.
- **Dependencies:** I-1. **Difficulty:** Medium. **Type:** Research.

### S-2. Boot signing/acceptance static evidence

- **Objective:** Establish, from artefacts only, what can be established:
  update-package signature chain, recovery image contents
  (`recovery.fstab`, updater scripts), and any `aboot` version strings
  obtainable from a dumped image **if** one is lawfully available from the
  update package's partition set (some updates ship full images; many do
  not — record whichever applies).
- **Why it matters:** This is the only route to G1 that cannot brick
  anything. Negative results ("no acceptance path visible in artefacts")
  are valuable and must be recorded as such.
- **Existing evidence:** `lk`-by-name behaviour *Reported* (2014 wiki);
  fuse downgrade barrier *Reported* (2014–2015 press + toolkit).
- **Work:** Certificate/signature inventory from I-1 artefacts; strings
  analysis limited to factual metadata; explicit Unknowns list updated.
- **Expected result:** G1 evidence memo: either a concrete acceptance
  question sharp enough to be safe to investigate further, or a frank
  "no path found in artefacts" conclusion that redirects effort to units/
  generations where a path is documented.
- **Dependencies:** I-1; benefits from S-1. **Difficulty:** High.
  **Type:** Research. **Hard rule:** no on-device probing of signing,
  fuse, or fastboot/EDL behaviour under this task.

### S-3. Fuse-state readability study (literature/driver level)

- **Objective:** Determine whether the reported post-51.1.4.1 eFuse
  condition can be *read* (nvmem/qfprom-style query, stock sysfs/proc
  exposure, bootloader version reporting) without any state change,
  using stock/mainline driver source and community write-ups as sources.
- **Why it matters:** Without a safe read method, units cannot be
  classified and G1 cannot be satisfied honestly; attempting the known
  downgrade routes is precisely what bricks devices.
- **Existing evidence:** Mainline DTSI contains a `qfprom` node
  (Audit-verified); stock-side exposure *Unknown*.
- **Work:** Source-level study only (stock DTB/kernel config from S-1,
  mainline qfprom driver, historical write-ups) producing a safe-query
  hypothesis *or* a conclusion that no safe read is known. No hardware
  queries until a method is argued safe on paper and reviewed.
- **Expected result:** Written safety case (or negative result) suitable
  for a future sacrificial-unit read — gated behind G3 before any run.
- **Dependencies:** S-1, I-2. **Difficulty:** High. **Type:** Research.

### S-4. Draft `bueller` board DTS skeleton (host-only)

- **Objective:** Starting from the stock DTB (S-1) cross-checked against
  the four mainline APQ8064 board files (I-2), draft a mainline-style
  board DTS skeleton with *Unknown* nodes left explicitly disabled and
  commented, **never invented**.
- **Why it matters:** This is the concrete bridge from research to a
  mainline kernel: it turns "no board DTS exists" into a reviewable gap
  list (memory, regulators, display path, storage, USB).
- **Existing evidence:** Mainline DTSI node inventory (Audit-verified).
- **Work:** DTS skeleton in a scratch tree outside the repo (or in-repo
  only once licenced/structured per M-1); `dtc` compile check on host.
- **Expected result:** Compilable skeleton + annotated Unknowns that map
  1:1 to remaining research questions.
- **Dependencies:** S-1, I-2, I-4 (chips). **Difficulty:** Medium–High.
  **Type:** Research + Implementation (host-only prototype).

### S-5. Non-stock input/display path study

- **Objective:** Document what a replacement userspace needs: Bluetooth
  remote pairing (chip from I-4, HID-over-BT profile, version question
  from §A), HDMI-CEC key behaviour (*Reported* today), HDMI modes/HDCP
  expectations for a Mesa/DRM compositor.
- **Why it matters:** Display+input is the minimum usable TV experience;
  both paths are currently one community source deep.
- **Existing evidence:** Kodi-wiki CEC keys; toolkit remote-preservation
  boundaries (Audit-read); mainline HDMI-TX node (Audit-verified).
- **Work:** Stock-source/DTB-level analysis (which drivers/properties the
  stock build uses for BT/CEC/HDMI) + mainline equivalents; no pairing
  experiments on borrowed hardware.
- **Expected result:** Input/display requirements note feeding the
  architecture decision and M-3.
- **Dependencies:** I-4, S-1. **Difficulty:** Medium. **Type:** Research.

### S-6. Recovery preservation plan

- **Objective:** Define G3 concretely: which original artefacts must be
  captured (full update package + hashes from I-1, any lawfully obtained
  partition images), where they are stored (outside the public repo —
  proprietary), and what "restorable" evidence is required before any
  on-device write is even proposed.
- **Why it matters:** The roadmap's "original firmware first" principle
  needs an operational form; without it, later stages will improvise.
- **Existing evidence:** Toolkit rollback scope (package/settings only —
  Audit-read); eMMC recovery *Reported* as documented but invasive.
- **Work:** Plan document with per-stage go/no-go checklist.
- **Expected result:** Signed-off G3 checklist referenced by §3 gates.
- **Dependencies:** I-1 (artefact inventory). **Difficulty:** Low–Medium.
  **Type:** Documentation.

## 3. Medium-term development (host builds first; device only through gates)

### M-1. Reproducible host build environment

- **Objective:** Pinned, documented host setup (cross toolchain versions,
  kernel tree commit, config) that builds an ARMv7 APQ8064 mainline kernel
  end-to-end on a clean machine. This is the project's first real code
  artefact.
- **Why it matters:** Every later experiment needs a trustworthy,
  reproducible kernel build; ad-hoc builds make boot failures undebuggable.
- **Existing evidence:** Mainline v6.6 APQ8064 files Audit-verified; I-2
  smoke compile may already provide a starting recipe.
- **Work:** Container or script (`scripts/` in-repo once I-6 lands),
  pinned toolchain hashes, build log committed for the baseline build.
- **Expected result:** One-command baseline kernel build; CI optional and
  only after the local build is boring.
- **Dependencies:** I-2, I-6. **Difficulty:** Medium. **Type:** Tooling →
  Implementation.

### M-2. Kernel bring-up to serial console (staged, gated)

- **Objective:** Progressively: (a) mainline kernel + S-4 skeleton DTS
  compiles; (b) QEMU/emulation assessment — note: no known `bueller`
  machine model exists in QEMU (*Hypothesis to verify*, not a fact);
  (c) only after G1+G2+G3, a first sacrificial-unit boot attempt aimed at
  serial output only, with the recovery path rehearsed beforehand.
- **Why it matters:** Serial output is the first honest milestone between
  "drivers exist upstream" and "this board boots".
- **Existing evidence:** Board templates (flo/yuga/qs600/ifc6410) show the
  pattern; `bueller` itself has never been shown booting non-stock code
  in this repository's research.
- **Work:** Host stages unconditionally; device stage strictly through
  the gate checklist, on a unit classified by S-3's method, with all
  artefacts/hashes recorded before power-on.
- **Expected result:** Either serial-console boot log (milestone) or a
  precise, published failure analysis. Both are progress; a bricked unit
  with no notes is not.
- **Dependencies:** M-1, S-4, G1, G2, G3. **Difficulty:** High.
  **Type:** Implementation.

### M-3. Userspace architecture spike (decision after G1)

- **Objective:** With G1 evidence in hand, prototype the *smallest*
  userspace each option needs to reach display+input: (stock-based
  hardening beyond the toolkit), (Android-based on a revived downstream
  tree using flo/mako-era trees as reference), (mainline Linux with
  Mesa/DRM/KMS and a TV shell). Compare against the §E criteria in
  DEVELOPMENT_STATUS and record the trade-off decision with evidence.
- **Why it matters:** Prevents the classic failure of building a full OS
  on the wrong kernel contract; the spike sizes each option before
  commitment.
- **Existing evidence:** §E comparison table; stock ceiling documented.
- **Work:** Time-boxed spikes on host/emulation where possible; decision
  memo with kill criteria per option.
- **Expected result:** One primary direction chosen *for stated reasons*,
  others parked with re-entry conditions. If G1 fails, the honest outcome
  of M-3 is "stock-based research publishing only" — also a valid result.
- **Dependencies:** G1, M-2 host stages. **Difficulty:** High.
  **Type:** Implementation + Documentation (decision record).

## 4. Long-term goals (unchanged from ROADMAP, now gated explicitly)

### L-1. Full hardware support under the chosen approach

- **Objective:** Display (HDMI modes), remote/Bluetooth + HDMI-CEC input,
  Ethernet/Wi-Fi, audio (incl. the Q6 firmware question) working on
  `bueller` under the M-3 decision.
- **Why / evidence / work:** Each subsystem's gap is itemised in
  DEVELOPMENT_STATUS §C; work proceeds subsystem-by-subsystem with the
  same evidence labelling. **Dependencies:** M-2, M-3. **Difficulty:**
  High. **Type:** Implementation.

### L-2. First usable system on a sacrificial unit

- **Objective:** Daily-usable basics — boot, input, display, apps/media —
  on a sacrificial test unit, distributable as a reproducible image built
  by M-1's environment (roadmap stage 7). **Dependencies:** L-1, G3
  maintained throughout. **Difficulty:** High. **Type:** Implementation.

### L-3. Maintenance, updates, community process

- **Objective:** Update/recovery strategy that can never strand a user's
  only copy of original firmware (architecture question 6), security
  maintenance for chosen components, and contribution processes (roadmap
  stage 8). **Dependencies:** L-2. **Difficulty:** Medium–High (process).
  **Type:** Documentation + Implementation.

## Explicit non-goals / do-not-do list (until gates say otherwise)

- No flashing, unlocking, downgrade, eFuse, fastboot/EDL, or
  repartitioning attempts or instructions — including replaying the
  2014 wiki's partition commands or CVE-2014-0973-era material, which are
  recorded as history only.
- No use of the Dirty COW toolkit path beyond its documented boundaries
  on a unit whose owner accepts those boundaries; it is a research
  reference, not a HellFireOS installation mechanism.
- No redistribution of Amazon firmware, blobs, or APKs; publish hashes,
  inventories, and analysis, keep artefacts private.
- No compatibility claims for other Fire TV models; `bueller` only.
- No architecture commitment before G1 evidence exists.

## Suggested sequencing at a glance

| Order | Task | Gate served | Device needed? |
| --- | --- | --- | --- |
| 1 | I-1 update-package inventory | informs G1 | No |
| 2 | I-2 mainline driver audit | G2 groundwork | No |
| 3 | I-3 community-tree audit | all | No |
| 4 | I-4 chip identification (FCC) | G2 | No |
| 5 | I-6 labelling + doc checker | hygiene | No |
| 6 | I-5 read-only protocol design | G3 prep | Design only |
| 7 | S-1 stock kernel/DTB extraction | G2 | No |
| 8 | S-2 signing static evidence | G1 | No |
| 9 | S-4 board DTS skeleton | G2 | No |
| 10 | S-3 fuse readability (paper study) | G1 safety | No |
| 11 | S-5 input/display study | M-3 input | No |
| 12 | S-6 recovery plan (G3 checklist) | G3 | No |
| 13 | M-1 reproducible kernel build | M-2 host stage | No |
| 14 | I-5 execution on sacrificial unit | confirms §B/§D | Yes — read-only, after G3 checklist exists |
| 15 | M-2 serial-console bring-up | first boot | Yes — only after G1+G2+G3 |
| 16 | M-3 userspace spike + decision | architecture | Host first |
| 17 | L-1 → L-2 → L-3 | usable system | Yes |

The highest-value next actions are: (1) rerun the corrected Debian census
against the archived index and compare it with debootstrap/mmdebstrap; (2)
complete a clean-environment kernel build reproduction; and (3) continue
primary-source work on G1 boot acceptance and G2 board wiring. All device
work remains blocked until G1/G2/G3 are passed.


## Maintenance priorities — 2026-12-28

1. Re-run the corrected Debian package census and validate the closure against
   debootstrap/mmdebstrap before restoring any package-size estimate.
2. Add/maintain CI for Python syntax, parser unit tests, and Markdown checks.
3. Keep README, roadmap, phase reports, and this plan synchronized; internal
   research phases must not be confused with roadmap stages.
4. Continue host-only kernel reproducibility and primary-source G1/G2 work.
5. Do not start device experiments while any of G1/G2/G3 remains NOT PASSED.
