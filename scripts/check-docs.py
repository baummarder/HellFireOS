#!/usr/bin/env python3
"""Check HellFireOS Markdown: relative links resolve, no tabs/trailing ws.

Usage: scripts/check-docs.py [root]   (default: repository root)
Exit 0 = clean, 1 = problems found. Stdlib only.
"""
import re
import sys
from pathlib import Path

LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")


def main() -> int:
    root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
    problems: list[str] = []
    checked = 0
    for f in sorted(root.rglob("*.md")):
        if ".git" in f.parts:
            continue
        text = f.read_text(encoding="utf-8")
        for i, line in enumerate(text.splitlines(), 1):
            if line.rstrip() != line:
                problems.append(f"{f.relative_to(root)}:{i}: trailing whitespace")
            if "\t" in line:
                problems.append(f"{f.relative_to(root)}:{i}: tab character")
        for m in LINK_RE.finditer(text):
            target = m.group(1).strip().strip("<>")
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            checked += 1
            path_part = target.split("#", 1)[0]
            if path_part and not (f.parent / path_part).resolve().exists():
                problems.append(f"{f.relative_to(root)}: broken relative link -> {target}")
    for p in problems:
        print("FAIL", p)
    print(f"checked {checked} relative links, {len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
