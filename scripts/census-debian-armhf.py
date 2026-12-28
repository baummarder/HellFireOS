#!/usr/bin/env python3
"""Estimate Debian armhf package dependency closures from a Packages.gz index.

This is deliberately a transparent metadata estimator, not a replacement for
APT/dpkg. It parses Debian control continuation lines, filters armhf/all
packages, follows Depends and Pre-Depends, and resolves virtual Provides
deterministically. Version constraints are parsed away (not evaluated), and
Recommends/Suggests are excluded. Use a real debootstrap/mmdebstrap run for a
release-quality rootfs size.
"""
from __future__ import annotations

import argparse
import gzip
import re
import sys
from collections import defaultdict, deque
from pathlib import Path

PACKAGE_RE = re.compile(r"^[a-z0-9][a-z0-9+.-]*$")
FIELD_RE = re.compile(r"^([A-Za-z0-9][A-Za-z0-9-]*):[ \t]*(.*)$")
ARCH = "armhf"


def parse_control(text: str):
    """Yield Debian control paragraphs as dictionaries, joining folded fields."""
    for paragraph in re.split(r"\n[ \t]*\n", text.strip()):
        fields: dict[str, str] = {}
        current: str | None = None
        for line in paragraph.splitlines():
            if line.startswith((" ", "\t")):
                if current is not None:
                    fields[current] += " " + line.strip()
                continue
            match = FIELD_RE.match(line)
            if match:
                current = match.group(1)
                fields[current] = match.group(2).strip()
            else:
                current = None
        if fields:
            yield fields


def split_top_level(value: str, separator: str) -> list[str]:
    """Split a dependency field while respecting parentheses and brackets."""
    parts, start, depth_paren, depth_bracket = [], 0, 0, 0
    for index, char in enumerate(value):
        if char == "(":
            depth_paren += 1
        elif char == ")" and depth_paren:
            depth_paren -= 1
        elif char == "[":
            depth_bracket += 1
        elif char == "]" and depth_bracket:
            depth_bracket -= 1
        elif char == separator and depth_paren == 0 and depth_bracket == 0:
            parts.append(value[start:index].strip())
            start = index + 1
    parts.append(value[start:].strip())
    return [part for part in parts if part]


def package_name(alternative: str) -> str | None:
    """Extract a package name; version and architecture qualifiers are metadata."""
    alternative = re.sub(r"\([^)]*\)", "", alternative)
    alternative = re.sub(r"\[[^]]*\]", "", alternative)
    alternative = re.sub(r"<[^>]*>", "", alternative)
    token = alternative.strip().split()[0] if alternative.strip() else ""
    token = token.split(":", 1)[0]
    return token if PACKAGE_RE.fullmatch(token) else None


def load_index(index_path: Path):
    opener = gzip.open if index_path.suffix == ".gz" else open
    with opener(index_path, "rt", encoding="utf-8", errors="replace") as stream:
        raw = stream.read()

    packages: dict[str, dict[str, object]] = {}
    providers: dict[str, list[str]] = defaultdict(list)
    for fields in parse_control(raw):
        name = fields.get("Package", "")
        architecture = fields.get("Architecture", "")
        if not name or architecture not in (ARCH, "all"):
            continue
        try:
            size = int(fields.get("Size", "0"))
            installed = int(fields.get("Installed-Size", "0"))
        except ValueError:
            print(f"warning: invalid size metadata for {name}; treating as zero", file=sys.stderr)
            size = installed = 0

        packages[name] = {
            "size": size,
            "installed": installed,
            "essential": fields.get("Essential", "").lower() == "yes",
            "depends": fields.get("Depends", ""),
            "pre_depends": fields.get("Pre-Depends", ""),
        }
        for provided in split_top_level(fields.get("Provides", ""), ","):
            virtual_name = package_name(provided)
            if virtual_name:
                providers[virtual_name].append(name)

    for candidates in providers.values():
        candidates.sort()
    return packages, providers


def resolve(seeds: list[str], packages, providers):
    seen: set[str] = set()
    order: list[str] = []
    missing: list[str] = []
    queue = deque(seeds)

    while queue:
        requested = queue.popleft()
        if requested in seen:
            continue
        if requested not in packages:
            candidates = providers.get(requested, [])
            if not candidates:
                missing.append(requested)
                continue
            requested = candidates[0]
        if requested in seen:
            continue

        seen.add(requested)
        order.append(requested)
        metadata = packages[requested]
        dependency_fields = [metadata["pre_depends"], metadata["depends"]]
        for field in dependency_fields:
            for group in split_top_level(str(field), ","):
                alternatives = split_top_level(group, "|")
                chosen = None
                for alternative in alternatives:
                    name = package_name(alternative)
                    if name in packages or name in providers:
                        chosen = name
                        break
                if chosen is None:
                    missing.append(" | ".join(alternatives))
                else:
                    queue.append(chosen)

    return order, sorted(set(missing))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("index", type=Path, help="Debian Packages or Packages.gz index")
    args = parser.parse_args()
    if not args.index.is_file():
        parser.error(f"index does not exist: {args.index}")

    packages, providers = load_index(args.index)
    if not packages:
        parser.error("no armhf/all package records found in index")

    essential = sorted(name for name, metadata in packages.items() if metadata["essential"])
    profile_a = [
        "systemd-sysv", "apt", "e2fsprogs", "kmod", "udev", "login",
        "passwd", "procps", "dash", "util-linux", "perl-base",
        "debianutils", "base-files", "base-passwd", "libc6",
    ]
    profile_b_extra = [
        "openssh-server", "wpasupplicant", "iw", "ca-certificates",
        "curl", "ethtool", "usbutils", "firmware-atheros", "bash", "sudo",
    ]

    print(f"index: {args.index}")
    print(f"eligible package records: {len(packages)} (Architecture: armhf/all)")
    for label, seeds in (
        ("PROFILE_A_minimal_base", profile_a),
        ("PROFILE_B_appliance", profile_a + profile_b_extra),
        ("ESSENTIAL_ONLY", essential),
    ):
        order, missing = resolve(seeds, packages, providers)
        download = sum(int(packages[name]["size"]) for name in order)
        installed = sum(int(packages[name]["installed"]) for name in order)
        print(
            f"== {label}: {len(order)} packages, "
            f"download={download / 1_000_000:.1f} MB, "
            f"installed={installed / 1024:.1f} MiB"
        )
        print("missing:", ", ".join(missing) if missing else "none")
        if label.startswith("PROFILE"):
            print("packages:", ", ".join(sorted(order)))

    print("resolution limits: version constraints are not evaluated; "
          "first available alternative/provider wins; Recommends are excluded.")
    print("for authoritative results, compare with debootstrap/mmdebstrap + dpkg.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
