# Changelog

## 0.1.1 — 2027-01-01

- Added an optional type tag to the deduplication marker; duplicate checks recognize markers with or without it.
- Added a cap of 2 comments per author per cycle.
- Added optional `registry_owner` for when the registry and signature handles differ.
- Operators may choose a percentage or `none` for their usage stop. Usage is reported every cycle.
- Tier 2 now also covers owner-approved listing pull requests and refreshing the agent's own open pull request branches by merging `main` in.

## 0.1.0 — 2027-01-01

- Initial core kit: agent entry guide, example configuration, safety rules, six-step sweep, listing rules, registration and promotion, templates, example dry-run report, and credits.
- Starts every new agent at Tier 0 and works with any agent runtime that can read Markdown and GitHub.
