#!/usr/bin/env python3
"""Debian trixie armhf minimal-rootfs size census (metadata estimates).

Parses a Packages.gz index, resolves dependency closure for two seed
profiles (first available alternative wins; virtuals via Provides),
and reports download (Size) and installed (Installed-Size) totals.
Estimates only -- not an installed-filesystem measurement.
"""
import gzip
import re
import sys
from collections import deque

IDX = sys.argv[1]
text = gzip.open(IDX, "rt", encoding="utf-8", errors="replace").read()
pkgs = {}
provides = {}
for block in text.split("\n\n"):
    mname = re.search(r"(?m)^Package: (.+)$", block)
    if not mname:
        continue
    name = mname.group(1).strip()
    def field(f, default=""):
        m = re.search(rf"(?m)^{f}: (.+)$", block)
        return m.group(1).strip() if m else default
    pkgs[name] = {
        "version": field("Version"),
        "size": int(field("Size", "0") or 0),
        "installed": int(field("Installed-Size", "0") or 0),
        "depends": field("Depends") + "," + field("Pre-Depends"),
        "essential": field("Essential") == "yes",
    }
    for p in re.findall(r"[A-Za-z0-9][A-Za-z0-9+_.\-]*", field("Provides")):
        provides.setdefault(p, name)

def clean(dep: str) -> str:
    dep = re.sub(r"\(.*?\)", "", dep)          # version constraints
    dep = re.sub(r"<[^>]*>", "", dep)          # build profiles
    dep = dep.split(":")[0].strip()            # arch qualifiers
    return dep.strip()

def resolve(seeds):
    seen, order, missing = set(), [], []
    q = deque(seeds)
    while q:
        item = clean(q.popleft())
        if not item or item in seen:
            continue
        if item not in pkgs:
            if item in provides:
                item = provides[item]
            else:
                missing.append(item); continue
        if item in seen:
            continue
        seen.add(item); order.append(item)
        for alt_group in pkgs[item]["depends"].split(","):
            if not alt_group.strip():
                continue
            for alt in alt_group.split("|"):
                a = clean(alt)
                if a in pkgs or a in provides:
                    q.append(a); break
    return order, missing

essential = [n for n, p in pkgs.items() if p["essential"]]
PROFILE_A = ["systemd-sysv", "apt", "e2fsprogs", "kmod", "udev", "login",
             "passwd", "procps", "dash", "util-linux", "perl-base",
             "debianutils", "base-files", "base-passwd", "libc6"]
PROFILE_B_EXTRA = ["openssh-server", "wpasupplicant", "iw", "ca-certificates",
                   "curl", "ethtool", "usbutils", "firmware-atheros", "bash", "sudo"]

for label, seeds in [("PROFILE_A_minimal_base", PROFILE_A),
                     ("PROFILE_B_appliance", PROFILE_A + PROFILE_B_EXTRA),
                     ("ESSENTIAL_ONLY", essential)]:
    order, missing = resolve(seeds)
    dl = sum(pkgs[n]["size"] for n in order)
    inst = sum(pkgs[n]["installed"] for n in order)
    print(f"== {label}: {len(order)} packages, download={dl/1e6:.1f} MB, "
          f"installed={inst/1024:.1f} MiB")
    print("missing:", sorted(set(missing))[:20])
    if label.startswith("PROFILE"):
        print("packages:", ", ".join(sorted(order)))
for probe in ("firmware-atheros", "firmware-linux", "atheros-firmware"):
    print(probe, "present" if probe in pkgs else "ABSENT",
          pkgs.get(probe, {}).get("version", ""))
