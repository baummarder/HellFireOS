# Security Policy

## Supported scope

HellFireOS is an early-stage research project. There are currently no released
custom OS images or supported production deployments.

Security reports are welcome for:
- vulnerabilities in code or scripts maintained in this repository;
- unsafe handling of firmware or other sensitive local files;
- security-relevant errors in project documentation that could cause harm;
- vulnerabilities introduced by project build or automation workflows.

Third-party firmware, stock Fire OS, and upstream projects are outside this
repository's direct maintenance scope. Reports about them may still be useful
for research, but please identify the affected upstream component.

## Reporting a vulnerability

**Please do not report suspected vulnerabilities in a public GitHub issue.**

Use GitHub's private vulnerability reporting feature for this repository if it
is enabled. If private reporting is unavailable, contact the repository
maintainers privately through their GitHub profile and include "Security
report" in the subject.

Please include, where possible:
- affected file, component, commit, or workflow;
- impact and conditions required to reproduce the issue;
- a minimal proof of concept that does not access other people's data or
  disrupt systems;
- relevant logs and version information, with secrets and personal data
  removed.

Do not include passwords, access tokens, private keys, personal information,
or proprietary firmware payloads in a report.

## Response expectations

The project is maintained on a best-effort basis. There is no guaranteed
response or remediation SLA. Maintainers will acknowledge reports when
practicable, assess scope and severity, and coordinate a fix and disclosure
where possible. Please allow maintainers reasonable time to investigate before
public disclosure.

## Release status

No custom HellFireOS release is currently available. This policy will be
updated when supported releases and a formal security maintenance process
exist.
