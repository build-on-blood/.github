#!/usr/bin/env python3
"""Count awesome-blood catalogue entries and verified links.

Mirrors the counting method of awesome-blood's own checker
(scripts/check_awesome.py): an entry is a line matching the ENTRY regex
outside the Contents section; verified links are the entries of
links.json's "verified_links" list. Prints JSON to stdout.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ENTRY = re.compile(r"^- \[([^\]]+)\]\(([^)]+)\) - (.+)$")


def main() -> int:
    root = Path(sys.argv[1])
    text = (root / "README.md").read_text(encoding="utf-8")
    in_contents = False
    entries = 0
    for line in text.splitlines():
        if line.startswith("## "):
            in_contents = line[3:].strip() == "Contents"
            continue
        if not in_contents and ENTRY.match(line):
            entries += 1
    allow = json.loads((root / "links.json").read_text(encoding="utf-8"))
    print(json.dumps({
        "entries": entries,
        "verified_links": len(allow["verified_links"]),
    }))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
