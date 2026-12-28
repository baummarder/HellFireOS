# Read-Only On-Device Inventory Protocol (Design)

Design only — **not yet executed**. Purpose: capture ground-truth identity
and layout facts from a sacrificial `bueller` unit without writing to it,
to confirm/refute the 2014 GPT table and build identifiers recorded in
[boot-process.md](boot-process.md) and
[firmware-5.2.7.4-inventory.md](firmware-5.2.7.4-inventory.md).
Execution additionally requires the G3 recovery checklist from
[NEXT_STEPS.md](NEXT_STEPS.md) S-6 to exist, even though this protocol
itself performs no writes.

## Unit eligibility

- Hardware the owner can afford to lose; stable mains power throughout.
- Record before connecting: seller/source, printed model (`CL1130`), any
  visible revision markings, photograph of labels (stored privately, not
  committed — serials/MACs stay out of the repository).
- Stock Fire OS present and booting to the stock launcher with network
  ADB or USB ADB working. If the unit does not boot stock, stop: this
  protocol does not cover recovery-mode work.

## Tier 0 — no-root ADB reads (always safe)

Run over USB ADB with the stock "USB debugging" switch left **on**
(remember: one global switch — see the stock guide):

```bash
adb shell getprop ro.product.device
adb shell getprop ro.product.model
adb shell getprop ro.build.version.incremental
adb shell getprop ro.build.fingerprint
adb shell getprop ro.build.version.sdk
cat /proc/partitions        # via: adb shell cat /proc/partitions
adb shell df
adb shell ls -l /dev/block/platform/msm_sdcc.1/by-name/
adb shell cat /proc/cmdline
```

Expected evidence value: build/generation identification without any
privilege escalation; `/proc/partitions` block-device sizes (mmcblk0 +
per-partition entries where visible without root) to compare against the
2014 GPT sizes; by-name symlink presence to confirm partition names on
this unit. Save raw outputs with timestamps+hashes in a private notes
area; commit only transcribed facts (no serials, MACs, or IPs).

Interpretation rules:

- Match on build identity first. Only Fire OS 5.2.7.4 / incremental
  `51.6.5.6_user_656639420` units directly confirm/refute the inventory
  package's layout expectations.
- `/proc/partitions` sizes are in 1 KiB blocks; convert explicitly and
  record the conversion. A mismatch is a finding, not an error to hide.
- Absence of by-name listing without root is expected on some builds —
  record "not visible at Tier 0" rather than escalating automatically.

## Tier 1 — toolkit temp-root reads (optional, gated)

Only if Tier 0 leaves the partition-size question open **and** the owner
explicitly accepts the Fire TV Bueller Toolkit's documented boundaries
([stock guide](../guides/stock-fire-os.md)): temp root is in-memory only,
reboot restores `run-as`, the toolkit writes no partitions. Tier 1 adds
only read commands through that root shell (e.g. `ls -l` on by-name
devices, `cat /proc/partitions`, block-device sizes via `blockdev`/
`lsblk`-equivalents if present). No package changes, no settings changes,
no `reboot edl`, no fastboot/EDL probing in this protocol — ever. Those
belong to a future, separately-gated experiment design (NEXT_STEPS M-2).

## Stop conditions

Stop and record instead of pushing on if: build identity differs from
expectations; ADB becomes unstable; the unit reboots unexpectedly; any
command would require leaving the read-only set above. A stopped,
documented attempt is a valid result.

## Output format

One committed note per unit (no serials): device label `unit-A` etc.,
date, tier reached, build identity table, partition name/size table
transcribed with units and conversion shown, deviations from the 2014
table and from the 5.2.7.4 package inventory, and open questions created.
