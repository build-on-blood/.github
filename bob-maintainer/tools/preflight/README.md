# Preflight — check a catalogue change before it lands

A small harness for maintainers of an awesome-list-style catalogue (a README
of entries plus a `links.json` allowlist, guarded by the repo's own checker
script). It exists because listing changes kept reaching the main branch with
defects the repo's own checker would have caught in seconds — malformed
entries, licence claims that disagree with the source project, and diff counts
stated from memory instead of from the files.

Run it on the exact files you are about to submit or merge. It does three
things, in order:

1. **Runs the catalogue repo's own checker** (`scripts/check_awesome.py`)
   against the proposed `README.md` and `links.json`, in a full copy of the
   repo, and prints the checker's counts, every error line, and its verdict
   verbatim. (The full checker output is kept in `last-checker-output.txt`.)
   A failure cause should only ever be quoted from this output — never
   inferred from a check's name.
2. **Re-derives the diff** against a base pair of files: exact added/removed
   entry counts and link deltas, counted from the files themselves.
3. **Verifies licences for added entries.** For every new entry pointing at a
   GitHub repository, it fetches the project's licence file (including the
   dual-licence `LICENSE-MIT` + `LICENSE-APACHE` pattern) and compares it
   with the licence the entry states — `(MIT)`, `(Apache-2.0)`, `(no licence)`,
   and so on. A fetch failure is reported as UNVERIFIED, never passed
   silently.

Every run appends one line to `preflight-log.md` in the working directory —
timestamp, files checked, verdict — so the checks themselves leave a record.

## Usage

```
python3 preflight.py --repo <checkout of the catalogue repo> \
    --readme <proposed README.md> --links <proposed links.json> \
    --base-readme <current README.md> --base-links <current links.json>
```

`--readme`/`--links` default to the checkout's own files; `--base-*` enables
the diff and licence checks; `--skip-licence` skips the network checks.

Exit code 0 means PASS: the checker is green and no licence contradiction was
found. Anything else stops the submission — fix the lines locally, not on the
main branch.

Requires Python 3.10+ and network access for the licence checks. No
third-party packages.

## The misses log

`MISSES.md` is the companion practice: every defect that reaches the main
branch gets one line with a root-cause class (unrun checker, inferred cause,
stale source, secondhand relay, diff-from-title). When a class repeats, it
graduates into a blocking check here. A lesson that stays prose gets missed
again; a gate does not.

## Licence

MIT — see `LICENSE`.
