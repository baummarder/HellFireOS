# Contributing to HellFireOS

Thanks for your interest in the project. Contributions are welcome, including
documentation corrections, reproducible research, scripts, tests, and technical
reviews.

HellFireOS is an early-stage research project. No working custom OS or
installable image exists yet. Please read the [README](README.md), the
[roadmap](ROADMAP.md), and the [development status](docs/research/DEVELOPMENT_STATUS.md)
before proposing substantial changes.

## Before opening an issue or pull request

1. Search existing issues and pull requests for related work.
2. Check the current roadmap and safety gates.
3. Describe what you observed, how to reproduce it, and which evidence supports
   the claim.
4. Separate verified results from reports, hypotheses, and unknowns.

## Contribution guidelines

- Keep changes focused and explain their purpose.
- Preserve the distinction between HellFireOS (Android-based) and
  HellFireCFW (Linux-based). They are related research efforts, not one
  combined userspace.
- Do not present host compilation as proof of hardware functionality.
- Do not invent board wiring, pin assignments, voltages, partition layouts,
  firmware compatibility, or boot behaviour.
- Cite primary sources where possible and include URLs, versions, hashes, and
  commands needed to reproduce host-side results.
- Update relevant documentation when code, scripts, evidence, or project status
  changes.
- Add or update tests for scripts and tooling.
- Keep generated build products, downloaded firmware, proprietary blobs,
  credentials, and personal data out of commits.
- Do not add files extracted from proprietary firmware. Publish hashes and
  analysis instead, unless redistribution rights are explicitly established
  and documented for the exact file.
- Never claim a safety gate has passed without the evidence and review required
  by the gate.

## Safety boundaries

The project currently treats G1 (boot acceptance), G2 (board wiring), and G3
(recovery/test readiness) as NOT PASSED unless the safety-gate document says
otherwise.

Contributions must remain host-side and read-only with respect to the device
while any required gate is open. Do not submit instructions or scripts for
flashing, unlocking, downgrading, bypassing boot protections, changing
partitions, modifying fuses, or performing irreversible device experiments.
Do not ask reviewers to test unverified procedures on their only device.

## Pull request process

- Use the pull request template.
- State the problem, the approach, and the evidence.
- List tests actually run and their results. Do not mark tests as passed if they
  were not run.
- Identify documentation and roadmap sections affected.
- Call out licensing, firmware provenance, and safety implications.
- Keep unrelated formatting or refactoring out of the change.

By submitting a contribution, you agree that it is provided under the
repository's Apache License 2.0, subject to the license's terms. Do not submit
third-party material unless you have the right to contribute it under those
terms.

## Questions

For project questions, use a GitHub issue with the appropriate template. For
security-sensitive reports, follow [SECURITY.md](SECURITY.md).
