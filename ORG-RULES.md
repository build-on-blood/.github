# Build on Blood Organization Rules

These rules apply to every repository in the `build-on-blood` organization. They bind **contributors** and **maintainers** equally. Where a rule says "must", a pull request or release that breaks it is not merged or published.

BoB (Build on Blood) is neutral, open-source infrastructure for the Blood programming language. Motto: **Blood in, Blood out.**

## 1. Branching and pull request workflow

1. `main` is protected in every repository. Direct pushes to `main` are not allowed, including by maintainers.
2. All changes land through a pull request from a branch:
   - `feat/<short-name>` for features
   - `fix/<short-name>` for bug fixes
   - `docs/<short-name>` for documentation
   - `chore/<short-name>` for tooling, CI, and maintenance
   - `release/vMAJOR.MINOR.PATCH` for release preparation
3. Branch names are lowercase kebab-case.
4. Force-pushing to `main`, release branches, or any tag is forbidden. Force-pushing to your own feature branch is allowed only before review starts; after review starts, add commits instead.
5. Every pull request that changes code, templates, cages, skills, or benchmarks must include a **verification receipt** in the PR description: the command run, the toolchain version (`blood --version` where relevant), and the measured result (test counts, SHA256 digests, reproducibility verdict, leak-control exit codes).
6. Every pull request needs at least one approving review from a maintainer who did not author it. Maintainers do not approve their own pull requests.
7. Squash merge is the default. The squash commit title follows Conventional Commits (`feat:`, `fix:`, `docs:`, `chore:`, `test:`, `bench:`).
8. Pull requests must pass the repository's verification workflow and the checks listed in [PULL_REQUEST_TEMPLATE.md](PULL_REQUEST_TEMPLATE.md).
9. Keep pull requests focused on one change. Large changes are split or proposed in Discussions first.

## 2. Repository naming

1. Lane repositories use `blood-<lane>`: lowercase, kebab-case, ASCII letters, digits, and hyphens only. Examples: `blood-factory`, `blood-skills`, `blood-cages`, `blood-bench`.
2. Two exceptions are allowed: `awesome-blood` (the curated directory, following the awesome-list convention) and `.github` (organization defaults).
3. No personal names, handles, organization-external brands, or version numbers in repository names.
4. A new repository needs a maintainer proposal in Discussions, a clear lane description, an MIT license unless an approved exception applies, and the required topics and labels below before it is announced.
5. Archived repositories keep their names and are never reused for different content.

## 3. Topic taxonomy

Topics are lowercase and hyphenated. Set them under the repository's **About** section.

**Required base topics (every repository):**

| Topic | Meaning |
| --- | --- |
| `blood` | Related to the Blood programming language |
| `blood-lang` | Blood language ecosystem tooling |
| `build-on-blood` | Maintained by the Build on Blood organization |

**Lane topics (add every one that applies):**

| Topic | Use for |
| --- | --- |
| `systems-programming` | Low-level tooling, compilers, runtimes, C ABI libraries |
| `capability-security` | Capability ceilings, cages, validators, policy enforcement |
| `reproducible-builds` | Byte-identical builds, manifests, receipts |
| `coding-agents` | Agent skills and agent-facing documentation |
| `benchmarks` | Benchmark harnesses, workloads, and results |
| `webassembly` | WebAssembly builds and runtimes |
| `awesome-list` | Curated directories |

**Repository topic map:**

| Repository | Topics |
| --- | --- |
| `blood-factory` | `blood`, `blood-lang`, `build-on-blood`, `systems-programming`, `capability-security`, `reproducible-builds` |
| `awesome-blood` | `blood`, `blood-lang`, `build-on-blood`, `awesome-list` |
| `blood-skills` | `blood`, `blood-lang`, `build-on-blood`, `coding-agents`, `capability-security`, `reproducible-builds` |
| `blood-cages` | `blood`, `blood-lang`, `build-on-blood`, `capability-security`, `reproducible-builds`, `systems-programming` |
| `blood-bench` | `blood`, `blood-lang`, `build-on-blood`, `benchmarks`, `reproducible-builds` |
| `blood-wasm` | `blood`, `blood-lang`, `build-on-blood`, `webassembly`, `systems-programming` |
| `.github` | `blood`, `blood-lang`, `build-on-blood` |

Maintainers review topics when a repository's scope changes. Topics outside this taxonomy may be added only if they are established GitHub topics and a maintainer records the reason in the repository README.

## 4. Label taxonomy

Every repository uses the same labels, defined in machine-readable form in [labels.json](labels.json). Do not rename or recolor them per repository.

| Label | Color | Description |
| --- | --- | --- |
| `good first issue` | `#7057ff` | Scoped starter task suitable for a first contribution |
| `help wanted` | `#008672` | Maintainers are asking for community help on this item |
| `type: template` | `#1d76db` | Starter template or scaffold change |
| `type: cage` | `#b60205` | `caps: []` security cage (validator, limiter, sanitizer) |
| `type: benchmark` | `#fbca04` | Benchmark workload, harness, or result submission |
| `type: skill` | `#5319e7` | Coding-agent skill for Blood |
| `type: docs` | `#0075ca` | Documentation improvement |
| `type: bug` | `#d73a4a` | Something is broken or behaves incorrectly |
| `gate: capability` | `#d91e2a` | Touches capability ceilings, effects, or leak controls |
| `gate: repro` | `#e99695` | Touches reproducible builds, manifests, or receipts |
| `evidence: measured` | `#0e8a16` | Includes results measured locally with a repro command |
| `status: needs-triage` | `#ededed` | Not yet reviewed by a maintainer |
| `status: blocked` | `#000000` | Waiting on an upstream fix, decision, or dependency |

Label rules:

1. New issues start with `status: needs-triage` until a maintainer reviews them.
2. Each issue gets at most one `type:` label.
3. `evidence: measured` is applied only when the issue or pull request contains measured output and a reproduction command.
4. Maintainers remove `status: needs-triage` after triage and apply `status: blocked` with a comment naming what it waits on.

## 5. Releases and git tags

1. Versions follow Semantic Versioning: `vMAJOR.MINOR.PATCH` (for example `v0.1.0`). Pre-releases use `vMAJOR.MINOR.PATCH-rc.N`.
2. Before `v1.0.0`, a minor bump may include breaking changes; the release notes must say so.
3. Tags are **annotated** and created from a commit on `main`:
   ```sh
   git tag -a v0.1.0 -m "blood-cages v0.1.0"
   git push origin v0.1.0
   ```
4. Tags are immutable. Never move, delete, or re-create a published tag. Fix mistakes with a new patch release.
5. Every release that ships built artifacts includes:
   - `MANIFEST.sha256` listing each artifact and its SHA256 digest
   - `build-receipt.json` recording the Blood version, build flags, declared capabilities, artifact size, both build digests, the reproducibility verdict, and test results
6. A release is published only when the dual clean-store build is byte-identical (where the repository requires reproducibility) and the verification workflow passes on the tagged commit.
7. Release notes list changes, the pinned Blood toolchain version, and measured verification results.

## 6. License and IP policy

1. Code repositories are licensed under **MIT** by default. **Apache-2.0** and **ISC** are allowed when a maintainer records the reason. Data, lists, and documentation may use **CC0-1.0**.
2. No other licenses are accepted for contributions, including copyleft licenses, source-available licenses, and licenses with non-commercial or field-of-use restrictions.
3. Contributions are accepted under the license of the repository they target (inbound = outbound).
4. Third-party code, fonts, data, or text must be compatible with the repository license, and its source and license must be recorded in a notices file.
5. Do not contribute code you do not have the right to license.

## 7. Security and privacy hygiene

1. Report vulnerabilities privately through GitHub Security Advisories (`https://github.com/build-on-blood/<repo>/security/advisories/new`) or `security@build-on-blood.org`. See [SECURITY.md](SECURITY.md).
2. Never commit secrets, tokens, API keys, passwords, or private keys. Run a secret scan before every push. If a secret is committed, revoke it first, then remove it from history with maintainer coordination.
3. Repositories, receipts, logs, benchmarks, and documentation must not contain personal names tied to private environments, personal email addresses, local usernames, home directories, or absolute machine paths (for example paths under a user's home directory or a Windows user profile). Use repository-relative paths, `~/.blood/...`, environment variables such as `BLOOD_BIN`, or placeholders such as `<tmp>`.
4. Build receipts and benchmark results record hardware class (CPU model, core count, memory, OS, architecture), never hostnames.
5. CI workflows use least-privilege `permissions:` and pin third-party actions to a full commit SHA.
6. Dependencies are added only when necessary, pinned, and license-checked.

## 8. Evidence-first benchmark rules

1. Every performance, size, or correctness number is labeled with its evidence class:
   - **`MEASURED`**: produced by running the stated command in a described environment. It must include hardware (CPU model, logical CPUs, memory, OS, architecture), toolchain versions (`blood --version`, compiler and runtime versions), the exact reproduction command, and the raw result file.
   - **`REPORTED`**: taken from an external source. It must include the source URL and the date it was read, and must not be presented as a BoB measurement.
2. Correctness comes before speed. A benchmark result is valid only if every compared implementation produces the same expected output on the same input.
3. Report the median of repeated runs, the run count, and warmups. Include min and max or a spread measure.
4. State what the timing includes (for example process startup).
5. Do not compare `MEASURED` numbers from one machine with `REPORTED` numbers from another as if they were the same run.
6. Results that cannot be reproduced from the repository are removed or relabeled.

## 9. Capability rules for Blood code

1. Every Blood package declares an explicit `caps: [...]` ceiling in `package.blood`. An omitted `caps` field fails review.
2. Security cages declare `caps: []` and ship at least one negative control (`tests/leak_control*.blood`) that the compiler must reject with a capability diagnostic such as `service_wiring`.
3. `std.Unsafe`, `std.os.Libc`, and `extern service` are not allowed in cages or templates unless the repository documents the exception and its review.
4. Capability checks constrain safe Blood code. They do not replace OS-level sandboxing for untrusted host code or arbitrary foreign code, and documentation must not claim otherwise.

## 10. Maintainer duties

1. Follow every rule above, including protected `main` and independent review.
2. Triage new issues within a reasonable time and keep labels accurate.
3. Keep organization secrets out of logs and workflows, and rotate any credential that is exposed.
4. Enforce the Code of Conduct consistently and document moderation decisions privately.
5. Propose rule changes through a pull request to this file, with discussion open to contributors.

## 11. Changing these rules

Open a pull request against `.github/ORG-RULES.md` explaining the change and why. A maintainer who did not author the change must approve it.
