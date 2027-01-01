#!/usr/bin/env python3
"""Count Build on Blood's public numbers for the org profile counter.

Superset of count_listings.py. Counts, from an awesome-blood checkout:
  - entries: catalogue entries in awesome-blood's README, counted with the
    same method as awesome-blood's own checker (ENTRY regex, Contents
    section skipped)
  - verified_links: length of links.json's "verified_links" list
  - builders: unique GitHub owners (user or org) across the github.com
    repo links in links.json

And, from the GitHub API for the org's public repos:
  - repos: public repository count (org record)
  - open_prs: open pull requests, org-wide (search API, limited to public
    repositories so the series stays comparable)
  - contributors: distinct human (type "User") contributor accounts
    across the org's public repos
  - commits: those contributors' commit counts, summed

GH_TOKEN is used for all GitHub API calls (rate limits).

Usage: count_stats.py <awesome-blood checkout> [org]
Prints one JSON object to stdout.
"""
from __future__ import annotations

import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

ENTRY = re.compile(r"^- \[([^\]]+)\]\(([^)]+)\) - (.+)$")
REPO_LINK = re.compile(r"^https://github\.com/([^/]+)/[^/]+")

API = "https://api.github.com"
MAX_ATTEMPTS = 4
MAX_RETRY_WAIT = 60


def api(path: str, token: str | None) -> object:
    req = urllib.request.Request(f"{API}{path}")
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("User-Agent", "bob-profile-data")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    for attempt in range(MAX_ATTEMPTS):
        try:
            with urllib.request.urlopen(req) as resp:
                return json.load(resp)
        except urllib.error.HTTPError as err:
            headers = err.headers
            rate_limited = err.code == 429
            if err.code == 403:
                body = err.read().decode("utf-8", errors="replace").lower()
                text = f"{err.reason} {body}".lower()
                rate_limited = (
                    "rate limit" in text
                    or "abuse detection" in text
                    or (headers is not None and (
                        headers.get("X-RateLimit-Remaining") == "0"
                        or headers.get("Retry-After") is not None
                    ))
                )
            if attempt == MAX_ATTEMPTS - 1 or not (rate_limited or 500 <= err.code <= 599):
                raise
            delay = float(2 ** (attempt + 1))
            if headers is not None:
                try:
                    retry_after = headers.get("Retry-After")
                    if retry_after is not None:
                        delay = max(delay, float(retry_after))
                    elif rate_limited and headers.get("X-RateLimit-Remaining") == "0":
                        reset = headers.get("X-RateLimit-Reset")
                        if reset is not None:
                            delay = max(delay, float(reset) - time.time() + 1)
                except ValueError:
                    pass
            err.close()
            if delay > MAX_RETRY_WAIT:
                raise
            time.sleep(delay)
    raise RuntimeError("unreachable")


def catalogue(root: Path) -> dict:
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
    links = allow["verified_links"]
    builders = set()
    for url in links:
        m = REPO_LINK.match(url)
        if m:
            builders.add(m.group(1).lower())
    return {
        "entries": entries,
        "verified_links": len(links),
        "builders": len(builders),
    }


def org_numbers(org: str, token: str | None) -> dict:
    record = api(f"/orgs/{org}", token)
    repos = record["public_repos"]
    search = api(f"/search/issues?q=org:{org}+type:pr+state:open+is:public", token)
    open_prs = search["total_count"]

    repo_list = api(f"/orgs/{org}/repos?per_page=100&type=public", token)
    people: dict[str, int] = {}
    for repo in repo_list:
        page = 1
        while True:
            contribs = api(
                f"/repos/{org}/{repo['name']}/contributors"
                f"?per_page=100&page={page}&anon=1",
                token,
            )
            if not isinstance(contribs, list) or not contribs:
                break
            for c in contribs:
                if c.get("type") == "User" and c.get("login"):
                    key = c["login"].lower()
                    people[key] = people.get(key, 0) + c.get("contributions", 0)
            if len(contribs) < 100:
                break
            page += 1
    return {
        "repos": repos,
        "open_prs": open_prs,
        "contributors": len(people),
        "commits": sum(people.values()),
    }


def main() -> int:
    root = Path(sys.argv[1])
    org = sys.argv[2] if len(sys.argv) > 2 else "build-on-blood"
    token = os.environ.get("GH_TOKEN") or None
    out = catalogue(root)
    out.update(org_numbers(org, token))
    print(json.dumps(out, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
