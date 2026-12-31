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

Build on Blood (BoB) is a builder-first organisation for people shipping real things in public. We keep the bar high and the noise low: small teams, honest work, shipped code.

## New here?

- **Start here:** read [ORG-DATA.md](../ORG-DATA.md) and [ORG-RULES.md](../ORG-RULES.md).
- **Try it live:** open the [Blood Playground](https://build-on-blood.github.io/blood-playground/) and run the guided tour.
- **Browse the catalogue:** everything shipped is listed in [awesome-blood](https://github.com/build-on-blood/awesome-blood).
- **Help maintain:** see [CONTRIBUTING.md](../CONTRIBUTING.md) and [MAINTAINERS.md](../MAINTAINERS.md).

## What we do

- **Ship in public** — build logs, demos, and write-ups, not just repos.
- **Review each other's work** — direct, specific, useful feedback.
- **Keep the catalogue honest** — every project listed in [awesome-blood](https://github.com/build-on-blood/awesome-blood) is built by someone here, and actually works.

## Repositories

Start with the catalogue, then go deeper.

| Repository | Lane | What it is |
| --- | --- | --- |
| [awesome-blood](https://github.com/build-on-blood/awesome-blood) | Catalogue | The catalogue of Blood projects — what exists, who built it, and where it lives. |
| [blood-bench](https://github.com/build-on-blood/blood-bench) | Bench | The benchmark that measures what Blood can do: the official Blood Bench suite. |
| [blood-factory](https://github.com/build-on-blood/blood-factory) | Factory | The factory that builds with Blood: pipelines, recipes, and the machinery behind reproducible builds. |
| [state-of-blood](https://github.com/build-on-blood/state-of-blood) | Dispatch | The weekly dispatch of the Blood ecosystem — new builds, verified numbers, seals, listings, and the people behind them. |
| [blood-playground](https://github.com/build-on-blood/blood-playground) | Playground | The sandbox for trying Blood: experiments, proofs of concept, and the first place to touch Blood without commitment. |
| [ecosystem-watch](https://github.com/build-on-blood/ecosystem-watch) | Directory | Public, read-only record of projects built with Blood: what exists, where it was seen, whether it was verified, and whether it is listed. |
| [brand-kit](https://github.com/build-on-blood/brand-kit) | Brand | The Build on Blood brand kit: mark, wordmark, seal, badges, social previews, README banners, and the source that rebuilds every asset. |
| [blood-applications](https://github.com/build-on-blood/blood-applications) | Showcase | Applications built with Blood — the showcase. The catalogue stays the source of truth; the featured apps and demos live here. |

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
