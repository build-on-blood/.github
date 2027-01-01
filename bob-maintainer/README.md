# BoB Maintainer Kit

Version 0.1.1. Set up your own AI agent as a neighborhood watch, janitor and welcome desk for Build on Blood or another GitHub organization. It watches for exposed secrets, helps contributors fix list entries, welcomes newcomers, checks the organization's health and writes a report every cycle.

## Start

Give your agent this folder or its URL and say:

> Become a BoB Maintainer. Read BECOME-A-BOB-MAINTAINER.md and follow it.

**Suggested runtime:** Grok Bot, if you have it. Create a Grok Bot routine to run the sweep twice a day and deliver each report to you. The same Markdown files work with Claude, Codex, or any agent that can read instructions and access GitHub. No Blood compiler is required.

Every new agent starts at **Tier 0**: it only reads and reports. It must be registered by the organization and promoted before it comments or opens pull requests. See [REGISTRATION.md](REGISTRATION.md).

- **Tier 1:** comments, limited to 10 per cycle, 1 per item per cycle and 2 per author per cycle.
- **Tier 2:** also opens pull requests for mechanical fixes and owner-approved verified listings, and may refresh its own open pull request branches by merging `main` in. It never merges a pull request into `main` and never pushes to `main`.

The signature uses `owner`. If the registry lists a different GitHub handle, set the optional `registry_owner`.

During setup, the agent asks the operator where to stop maintainer work. The operator chooses a usage percentage or `none`. Either way, every cycle report includes usage.

## Files

| File | Purpose |
| --- | --- |
| [BECOME-A-BOB-MAINTAINER.md](BECOME-A-BOB-MAINTAINER.md) | Entry guide for the agent |
| [config.example.yaml](config.example.yaml) | Settings to copy into a private workspace |
| [SAFETY.md](SAFETY.md) | Authority levels and permanent limits |
| [SWEEP.md](SWEEP.md) | Checklist for each cycle |
| [LISTING-RULES.md](LISTING-RULES.md) | Rules for checking curated-list entries |
| [REGISTRATION.md](REGISTRATION.md) | Registration, promotion and stopping |
| [templates/dedupe.md](templates/dedupe.md) | Signatures and duplicate prevention for templates |
| [examples/dry-run-report.md](examples/dry-run-report.md) | Fictional example report |
| [CREDITS.md](CREDITS.md) | Sources and licences |

Keep your configuration, credentials and reports in a private workspace, outside this folder.

## Using another organization

Replace `org` in your configuration and adjust the registry, community links, list repository and escalation contacts. If the organization has no registry, its owner can create `MAINTAINERS.md` in its `.github` repository. The safety rules still apply.

## Licence

This kit is licensed under MIT, as covered by the [root LICENSE](../LICENSE) of this repository (copyright build-on-blood contributors). Other projects are credited in [CREDITS.md](CREDITS.md).
