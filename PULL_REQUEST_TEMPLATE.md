## Summary

- What does this pull request change, and why?

## Type

- [ ] `type: template`
- [ ] `type: cage`
- [ ] `type: benchmark`
- [ ] `type: skill`
- [ ] `type: docs`
- [ ] `type: bug`

## Verification receipt (required for code, template, cage, skill, or benchmark changes)

| Item | Value |
| --- | --- |
| Command run | |
| Toolchain (`blood --version`, compiler, runtime) | |
| Tests (passed / total) | |
| Reproducibility (build 1 SHA256 == build 2 SHA256) | |
| Negative leak controls (exit code and diagnostic) | |
| Artifact SHA256 and size, if built | |

## Checklist

- [ ] Branch name follows `feat/`, `fix/`, `docs/`, `chore/`, or `release/` and targets `main`
- [ ] Verification passes locally and the receipt above is filled in
- [ ] Blood packages declare an explicit `caps: [...]` ceiling
- [ ] Numbers are labeled `MEASURED` (hardware, toolchain, repro command) or `REPORTED` (source URL)
- [ ] No secrets, personal email addresses, local usernames, hostnames, or absolute machine paths
- [ ] License-compatible content only (MIT, Apache-2.0, ISC, CC0-1.0)
- [ ] Documentation updated if behavior changed
