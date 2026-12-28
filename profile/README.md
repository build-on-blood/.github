![Build on Blood](../brand/bob-wordmark-wide.jpg)

<p align="center">
  <img src="../brand/bob-banner-dark.svg" alt="BoB, Build on Blood. Blood in, Blood out." width="100%">
</p>

# BoB — Build on Blood

> **Blood in, Blood out.**

**Build on Blood** is a neutral, open-source organization for the [Blood programming language](https://github.com/anomalyco/blood). We build verified tooling, templates, security cages, benchmarks, and coding-agent skills that anyone can inspect, reproduce, and contribute to.

Every artifact we ship is meant to be checkable: explicit capability ceilings, byte-identical rebuilds, SHA256 manifests, and measured results with a reproduction command.

## Repositories

| Repository | Lane | What it is |
| --- | --- | --- |
| [blood-factory](https://github.com/build-on-blood/blood-factory) | Factory | Spec-to-verified-Blood pipeline: capability gate, reproducible builds, and starter templates. |
| [awesome-blood](https://github.com/build-on-blood/awesome-blood) | Directory | Curated list of Blood repositories, tools, and learning resources. |
| [blood-skills](https://github.com/build-on-blood/blood-skills) | Agents | Coding-agent skills for writing and verifying Blood 0.0.25 projects. |
| [blood-cages](https://github.com/build-on-blood/blood-cages) | Security | Drop-in `caps: []` Blood security cages with C ABI exports, manifests, and receipts. |
| [blood-bench](https://github.com/build-on-blood/blood-bench) | Benchmarks | Reproducible, hardware-tagged benchmark harness with cross-language correctness checks. |
| [blood-wasm](https://github.com/build-on-blood/blood-wasm) | WebAssembly (R&D) | WebAssembly target probes, starter templates, and Node.js runtime checks for Blood. |

## Quick start

```sh
git clone https://github.com/build-on-blood/blood-factory
cd blood-factory
make verify
```

You need Blood `0.0.25`, Clang, and Python 3.10 or newer. See [blood-factory TOOLCHAIN.md](https://github.com/build-on-blood/blood-factory/blob/main/TOOLCHAIN.md).

## Community

- **Discussions:** [blood-factory Discussions](https://github.com/build-on-blood/blood-factory/discussions) for questions, show and tell, templates and cages, and benchmarks.
- **Rules:** [ORG-RULES.md](../ORG-RULES.md) covers branching, repository names, topics, labels, releases and tags, licensing, security hygiene, and benchmark evidence for contributors and maintainers.
- **Contributing:** [CONTRIBUTING.md](../CONTRIBUTING.md)
- **Security reports:** [SECURITY.md](../SECURITY.md)
- **For coding agents:** [llms.txt](../llms.txt)

## Principles

1. **Evidence first.** Claims say `MEASURED` (with hardware, toolchain, and repro command) or `REPORTED` (with a source URL).
2. **Fail closed.** Missing capability declarations, missing receipts, or failed leak controls block a merge.
3. **Reproducible.** Release artifacts carry `MANIFEST.sha256` and `build-receipt.json`.
4. **Neutral.** BoB is independent community infrastructure and is not affiliated with any private project.

Licensed under the MIT License unless a repository states otherwise.
