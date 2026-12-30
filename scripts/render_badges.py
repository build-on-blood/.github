#!/usr/bin/env python3
"""Render the org profile counter badges as static SVGs.

Reads the counts JSON produced by count_stats.py and writes one
shields-style flat badge per measure into profile/badges/. The badges
are committed by the Profile data workflow, so the org profile shows
counted numbers with no external badge service involved.

Brand: label segment #111114, value segment #C8102E (BoB red).

Usage: render_badges.py <counts.json> <output dir>
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

BADGES = [
    ("projects", "projects listed", "entries"),
    ("builders", "builders", "builders"),
    ("contributors", "contributors", "contributors"),
    ("commits", "commits", "commits"),
    ("repos", "repos", "repos"),
]

LABEL_BG = "#111114"
VALUE_BG = "#C8102E"
CHAR_W = 6.6  # approx px per character, 11px Verdana
PAD = 6       # horizontal padding per segment side


def seg_width(text: str) -> int:
    return int(len(text) * CHAR_W) + PAD * 2


def badge(label: str, value: str) -> str:
    lw = seg_width(label)
    vw = seg_width(value)
    w = lw + vw
    lx = lw / 2
    vx = lw + vw / 2
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="20" role="img" aria-label="{label}: {value}">
  <title>{label}: {value}</title>
  <rect width="{lw}" height="20" fill="{LABEL_BG}"/>
  <rect x="{lw}" width="{vw}" height="20" fill="{VALUE_BG}"/>
  <g fill="#ffffff" text-anchor="middle" font-family="Verdana,DejaVu Sans,sans-serif" font-size="11">
    <text x="{lx:g}" y="14">{label}</text>
    <text x="{vx:g}" y="14">{value}</text>
  </g>
</svg>
'''


def main() -> int:
    counts = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    out = Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)
    for name, label, key in BADGES:
        (out / f"{name}.svg").write_text(
            badge(label, f"{counts[key]:,}"), encoding="utf-8"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
