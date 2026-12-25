# Contributing to Build on Blood

Thank you for helping build neutral, open-source infrastructure for the Blood programming language.

The organization-wide rules for branches, repository names, topics, labels, releases, licensing, security hygiene, and benchmark evidence are in [ORG-RULES.md](ORG-RULES.md). This file is the short path for contributors. If the two ever disagree, `ORG-RULES.md` wins.

## Before you start

1. Read the [Code of Conduct](CODE_OF_CONDUCT.md).
2. For anything larger than a small fix, open an issue or Discussion first so maintainers can confirm the approach.
3. Look for issues labeled `good first issue` or `help wanted`.

## Workflow

1. Fork the repository and create a branch from `main`:
   ```sh
   git switch -c feat/short-description
   ```
2. Make your change. Keep it focused on one thing.
3. Run the repository's verification command (for example `make verify`, `python3 scripts/verify_cage.py <cage>`, or `python3 run_bench.py`).
4. Open a pull request against `main` and fill in the pull request template, including the verification receipt: command, toolchain version, and measured result.
5. Respond to review comments with new commits. Do not force-push after review has started.

Direct pushes and force-pushes to `main` are not allowed.

## What we expect in a change

- Blood packages declare an explicit `caps: [...]` ceiling in `package.blood`.
- Cages and templates include negative controls that the compiler must reject.
- Built artifacts that are released carry `MANIFEST.sha256` and `build-receipt.json`.
- Numbers are labeled `MEASURED` (with hardware, toolchain, and repro command) or `REPORTED` (with source URL).
- No secrets, personal email addresses, local usernames, or absolute machine paths.
- License-compatible content only (MIT, Apache-2.0, ISC, or CC0-1.0).

## Commit and pull request titles

Use Conventional Commits: `feat:`, `fix:`, `docs:`, `chore:`, `test:`, `bench:`.

## Reporting security issues

Do not open public issues for vulnerabilities. Use GitHub Security Advisories or `security@build-on-blood.org`. See [SECURITY.md](SECURITY.md).
