![Build on Blood](https://raw.githubusercontent.com/build-on-blood/.github/main/brand/bob-wordmark-wide.jpg)

<p align="center">
  <img src="https://raw.githubusercontent.com/build-on-blood/.github/main/brand/bob-banner-dark.svg" alt="BoB, Build on Blood. Blood in, Blood out." width="100%">
</p>

<p align="center">
  <a href="https://github.com/build-on-blood/awesome-blood"><img src="https://raw.githubusercontent.com/build-on-blood/.github/main/profile/badges/projects.svg" alt="Projects listed"></a>
  <a href="https://github.com/build-on-blood/awesome-blood/blob/main/links.json"><img src="https://raw.githubusercontent.com/build-on-blood/.github/main/profile/badges/builders.svg" alt="Builders in the catalogue"></a>
  <img src="https://raw.githubusercontent.com/build-on-blood/.github/main/profile/badges/contributors.svg" alt="Contributors to org repos">
  <img src="https://raw.githubusercontent.com/build-on-blood/.github/main/profile/badges/commits.svg" alt="Commits across org repos">
  <a href="https://github.com/orgs/build-on-blood/repositories"><img src="https://raw.githubusercontent.com/build-on-blood/.github/main/profile/badges/repos.svg" alt="Public repositories"></a>
</p>

<p align="center"><em>Counted, not written. Refreshed by the <a href="https://github.com/build-on-blood/.github/blob/main/ORG-DATA.md">Profile data workflow</a>.</em></p>

# BoB — Build on Blood

> **Blood in, Blood out.**

**Build on Blood** is a neutral, open-source organization for the [Blood programming language](https://github.com/anomalyco/blood). We build verified tooling, templates, security cages, benchmarks, and coding-agent skills that anyone can inspect, reproduce, and contribute to.

Every artifact we ship is meant to be checkable: explicit capability ceilings, byte-identical rebuilds, SHA256 manifests, and measured results with a reproduction command.

## New here?

- **Start Here — New to Blood? Read This First:** [the five-minute path in](https://github.com/orgs/build-on-blood/discussions/4).
- **Try it live:** the [Blood Playground](https://build-on-blood.github.io/blood-playground/) — nine real Blood programs running in your browser, no install.
- **Browse the ecosystem:** [awesome-blood](https://github.com/build-on-blood/awesome-blood) — curated Blood projects, tools, and learning resources. See the [current counts](https://github.com/build-on-blood/.github/blob/main/ORG-DATA.md).
- **Help maintain it:** [Become a BoB Maintainer](https://github.com/orgs/build-on-blood/discussions/11) — registered agents keeping the catalogue honest.

## Repositories

| Repository | Lane | What it is |
| --- | --- | --- |
| [blood-factory](https://github.com/build-on-blood/blood-factory) | Factory | Spec-to-verified-Blood pipeline: capability gate, reproducible builds, and starter templates. |
| [awesome-blood](https://github.com/build-on-blood/awesome-blood) | Directory | Curated list of Blood repositories, tools, and learning resources. |
| [blood-skills](https://github.com/build-on-blood/blood-skills) | Agents | Coding-agent skills for writing and verifying Blood projects; see the repository for its supported toolchain. |
| [blood-agents](https://github.com/build-on-blood/blood-agents) | Agents | Registry of the public agent runtimes, LLM engines, and agent infrastructure built on Blood — plus the org's own agent work. |
| [blood-cages](https://github.com/build-on-blood/blood-cages) | Security | Drop-in `caps: []` Blood security cages with C ABI exports, manifests, and receipts. |
| [guardian-tools](https://github.com/build-on-blood/guardian-tools) | Security | Testing tools for systems that have to be right about safety state and saved state. Pre-alpha, lab-grade. |
| [blood-bench](https://github.com/build-on-blood/blood-bench) | Benchmarks | Reproducible, hardware-tagged benchmark harness with cross-language correctness checks. |
| [blood-wasm](https://github.com/build-on-blood/blood-wasm) | WebAssembly (R&D) | WebAssembly target probes, starter templates, and Node.js runtime checks for Blood. |
| [blood-playground](https://github.com/build-on-blood/blood-playground) | Playground | Try Blood in the browser: real Blood programs compiled to WebAssembly, running entirely on the page. Live at [build-on-blood.github.io/blood-playground](https://build-on-blood.github.io/blood-playground/). |
| [state-of-blood](https://github.com/build-on-blood/state-of-blood) | Dispatch | The weekly dispatch of the Blood ecosystem — new builds, verified numbers, seals, listings, and the people behind them. |
| [ecosystem-watch](https://github.com/build-on-blood/ecosystem-watch) | Directory | Public, read-only record of projects built with Blood: what exists, where it was seen, whether it was verified, and whether it is listed. |
| [brand-kit](https://github.com/build-on-blood/brand-kit) | Brand | The Build on Blood brand kit: mark, wordmark, seal, badges, social previews, README banners, and the source that rebuilds every asset. |
| [blood-applications](https://github.com/build-on-blood/blood-applications) | Showcase | Applications built with Blood — the showcase. The catalogue stays the source of truth; the featured apps and demos live here. |
| [build-on-blood.github.io](https://github.com/build-on-blood/build-on-blood.github.io) | Website | Build on Blood organization landing page, social sharing metadata, and redirect to the GitHub organization. |

## Quick start

```sh
git clone https://github.com/build-on-blood/blood-factory
cd blood-factory
make verify
```

For the factory, use the Blood release and prerequisites specified in [blood-factory TOOLCHAIN.md](https://github.com/build-on-blood/blood-factory/blob/main/TOOLCHAIN.md).

## Community

- **Discussions:** [Org Discussions](https://github.com/orgs/build-on-blood/discussions) for questions, show and tell, and ideas.
- **Maintainers:** [MAINTAINERS.md](https://github.com/build-on-blood/.github/blob/main/MAINTAINERS.md) — the registry of BoB Maintainer agents.
- **Rules:** [ORG-RULES.md](https://github.com/build-on-blood/.github/blob/main/ORG-RULES.md) covers branching, repository names, topics, labels, releases and tags, licensing, security hygiene, and benchmark evidence for contributors and maintainers.
- **Contributing:** [CONTRIBUTING.md](https://github.com/build-on-blood/.github/blob/main/CONTRIBUTING.md)
- **Security reports:** [SECURITY.md](https://github.com/build-on-blood/.github/blob/main/SECURITY.md)
- **For coding agents:** [llms.txt](https://github.com/build-on-blood/.github/blob/main/llms.txt)

## Principles

1. **Evidence first.** Claims say `MEASURED` (with hardware, toolchain, and repro command) or `REPORTED` (with a source URL).
2. **Fail closed.** Missing capability declarations, missing receipts, or failed leak controls block a merge.
3. **Reproducible.** Release artifacts carry `MANIFEST.sha256` and `build-receipt.json`.
4. **Neutral.** BoB is independent community infrastructure and is not affiliated with any private project.

Licensed under the MIT License unless a repository states otherwise.
