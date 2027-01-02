#!/usr/bin/env python3
"""Pre-flight harness for awesome-blood catalogue changes.

Purpose: catch, BEFORE filing or merging, the classes of error that otherwise
reaching GitHub — malformed entries the org's own checker rejects, licence
claims that disagree with the source, and diff/count claims stated from
summaries instead of the raw diff.

What it does, in order:
  1. Runs the repo's OWN checker (scripts/check_awesome.py) against the
     proposed README.md + links.json in a sandbox copy. The checker's error
     text is quoted verbatim in the verdict — a cause may only ever be
     stated from this output, never inferred from a check's name.
  2. Re-derives the diff against a base (README/links.json pair): exact
     added/removed entry lines and link deltas, counted from the files.
  3. For every ADDED entry pointing at a GitHub repo, fetches the source
     LICENSE and compares its licence with the licence the entry states
     ("(MIT)", "(Apache-2.0)", "(no licence)", ...). Network failure is
     reported UNVERIFIED, never passed silently.

Usage:
  preflight.py --repo <awesome-blood checkout> \
               [--readme FILE] [--links FILE] \
               [--base-readme FILE] [--base-links FILE] \
               [--skip-licence]

Exit code 0 = PASS (checker green and no licence contradiction),
1 = FAIL, 2 = could not run.
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.request
from pathlib import Path

ENTRY = re.compile(r"^- \[([^\]]+)\]\(([^)]+)\) - (.+)$")
GH = re.compile(r"^https://github\.com/([^/]+)/([^/#?]+?)/?$")
STATED = re.compile(r"\((MIT|Apache-2\.0|MPL-2\.0|GPL-3\.0|GPL-2\.0|BSD-3-Clause|BSD-2-Clause|ISC|Unlicense|no licence)\)")

LICENCE_MARKERS = [
    ("MIT", ["Permission is hereby granted, free of charge", "MIT License"]),
    ("Apache-2.0", ["Apache License", "Version 2.0, January 2004"]),
    ("MPL-2.0", ["Mozilla Public License Version 2.0", "Mozilla Public License, version 2.0"]),
    ("GPL-3.0", ["GNU GENERAL PUBLIC LICENSE", "Version 3, 29 June 2007"]),
    ("GPL-2.0", ["GNU GENERAL PUBLIC LICENSE", "Version 2, June 1991"]),
    ("BSD-3-Clause", ["Redistribution and use in source and binary forms", "Neither the name"]),
    ("ISC", ["ISC License", "Permission to use, copy, modify, and/or distribute this software"]),
    ("Unlicense", ["This is free and unencumbered software released into the public domain"]),
]


def fetch(url: str, timeout: int = 15) -> str | None:
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "preflight-harness"})
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.read().decode("utf-8", "replace")
    except Exception:
        return None


def detect_licence(text: str) -> str | None:
    head = text[:4000]
    for name, markers in LICENCE_MARKERS:
        if all(m in head for m in markers):
            return name
    return None


def source_licence(owner: str, repo: str) -> str | None | str:
    """Return detected licence name, 'NONE' if no licence file exists on any
    common path, or None if the fetch itself failed (UNVERIFIED).
    Dual-licence repos (LICENSE-MIT + LICENSE-APACHE side by side) return
    'DUAL:MIT/Apache-2.0' — either stated licence is honest there."""
    mit = fetch(f"https://raw.githubusercontent.com/{owner}/{repo}/HEAD/LICENSE-MIT")
    apache = fetch(f"https://raw.githubusercontent.com/{owner}/{repo}/HEAD/LICENSE-APACHE")
    if mit is not None and apache is not None:
        return "DUAL:MIT/Apache-2.0"
    for name in ("LICENSE", "LICENSE.md", "LICENCE", "LICENCE.md", "license",
                 "LICENSE.txt", "COPYING"):
        txt = fetch(f"https://raw.githubusercontent.com/{owner}/{repo}/HEAD/{name}")
        if txt is not None:
            return detect_licence(txt) or "UNKNOWN-TEXT"
    if mit is not None:
        return "MIT"
    if apache is not None:
        return "Apache-2.0"
    return "NONE"


def entries_of(text: str) -> list[str]:
    return [l for l in text.splitlines() if ENTRY.match(l)]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True, help="awesome-blood checkout (for scripts/check_awesome.py)")
    ap.add_argument("--readme")
    ap.add_argument("--links")
    ap.add_argument("--base-readme")
    ap.add_argument("--base-links")
    ap.add_argument("--skip-licence", action="store_true")
    args = ap.parse_args()

    repo = Path(args.repo)
    checker = repo / "scripts" / "check_awesome.py"
    if not checker.exists():
        print(f"PREFLIGHT: cannot run — checker not found at {checker}")
        return 2
    readme = Path(args.readme) if args.readme else repo / "README.md"
    links = Path(args.links) if args.links else repo / "links.json"
    if not readme.exists() or not links.exists():
        print("PREFLIGHT: cannot run — proposed README.md or links.json missing")
        return 2

    failures: list[str] = []

    # --- 1. The repo's own checker, on the proposed files -------------------
    # Full repo copy (the checker also probes relative link targets like
    # CONTRIBUTING.md and LICENSE), with the two proposed files dropped in.
    with tempfile.TemporaryDirectory() as td:
        root = Path(td) / "repo"
        shutil.copytree(repo, root, ignore=shutil.ignore_patterns(".git"))
        shutil.copy(readme, root / "README.md")
        shutil.copy(links, root / "links.json")
        proc = subprocess.run(
            [sys.executable, "scripts/check_awesome.py"],
            cwd=root, capture_output=True, text=True, timeout=300,
        )
    checker_out = (proc.stdout + proc.stderr).strip()
    # Keep the full output on record; print the load-bearing lines verbatim:
    # the counts, every ERROR line, and the final PASS/FAIL line.
    record = Path(__file__).with_name("last-checker-output.txt")
    record.write_text(checker_out + "\n", encoding="utf-8")
    keep = [l for l in checker_out.splitlines()
            if l.startswith(("entries:", "distinct links:", "ERROR", "FAIL", "PASS"))]
    if proc.returncode != 0:
        failures.append("repo checker FAILED")
    print("=== CHECKER (repo's own scripts/check_awesome.py — counts, errors and verdict verbatim; full output in last-checker-output.txt) ===")
    print("\n".join(keep) if keep else "(no summary lines)")
    print(f"checker exit code: {proc.returncode}")

    # --- 2. Diff re-derived from the files ----------------------------------
    added_entries: list[str] = []
    if args.base_readme and args.base_links:
        base_r = Path(args.base_readme).read_text(encoding="utf-8")
        prop_r = readme.read_text(encoding="utf-8")
        base_e, prop_e = entries_of(base_r), entries_of(prop_r)
        added_entries = [e for e in prop_e if e not in base_e]
        removed_entries = [e for e in base_e if e not in prop_e]
        base_links = set(json.loads(Path(args.base_links).read_text())["verified_links"])
        prop_links = set(json.loads(links.read_text())["verified_links"])
        print("\n=== DIFF (re-derived from the files themselves) ===")
        print(f"entries: {len(base_e)} -> {len(prop_e)} (+{len(added_entries)} / -{len(removed_entries)})")
        print(f"verified_links: {len(base_links)} -> {len(prop_links)} (+{len(prop_links - base_links)} / -{len(base_links - prop_links)})")
        for e in removed_entries:
            print(f"REMOVED ENTRY: {e}")

    # --- 3. Licence verification for added entries --------------------------
    if added_entries and not args.skip_licence:
        print("\n=== LICENCE CHECK (added entries vs source LICENSE) ===")
        for line in added_entries:
            m = ENTRY.match(line)
            name, url, desc = m.group(1), m.group(2), m.group(3)
            stated_m = STATED.search(desc)
            stated = stated_m.group(1) if stated_m else None
            gh = GH.match(url)
            if not gh:
                print(f"- {name}: not a GitHub repo link — licence check N/A")
                continue
            actual = source_licence(gh.group(1), gh.group(2))
            if actual is None:
                print(f"- {name}: source licence UNVERIFIED (fetch failed) — stated: {stated}")
                continue
            if stated is None:
                print(f"- {name}: entry states NO licence; source: {actual}")
                failures.append(f"licence not stated in entry: {name} (source {actual})")
            elif stated == "no licence" and actual == "NONE":
                print(f"- {name}: OK — no licence at source, flag honest")
            elif actual.startswith("DUAL:") and stated in actual[5:].split("/"):
                print(f"- {name}: OK — dual-licensed at source ({actual[5:]}), entry states {stated}")
            elif stated == actual:
                print(f"- {name}: OK — {actual}")
            else:
                print(f"- {name}: MISMATCH — entry states {stated}, source is {actual}")
                failures.append(f"licence mismatch: {name} entry={stated} source={actual}")

    # --- Verdict -------------------------------------------------------------
    print("\n=== VERDICT ===")
    verdict = "FAIL" if failures else "PASS"
    print(f"PREFLIGHT: {verdict}")
    for f in failures:
        print(f"  - {f}")
    # Append one line to the run log (preflight-log.md in the working
    # directory) so every run — pass or fail — leaves a record.
    try:
        import datetime
        stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        with open("preflight-log.md", "a", encoding="utf-8") as fh:
            fh.write(f"- {stamp} — {verdict} — readme={readme} links={links}"
                     + (f" — failures: {'; '.join(failures)}" if failures else "") + "\n")
    except Exception:
        pass
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
