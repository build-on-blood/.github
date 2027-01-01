# BoB Maintainer sweep

Run twice daily at the times in the operator's configuration, and on demand when the operator asks. Run the six steps in order. Re-verify findings live every cycle; earlier notes are claims, not sources. If two reads disagree, read again carefully. If you cannot confirm a finding, mark it UNKNOWN and do not comment on it.

## Before starting

- [ ] Load the private `config.yaml` and read [SAFETY.md](SAFETY.md).
- [ ] Check current usage. Apply `usage_stop` if the operator chose a percentage; continue if the operator chose `none`. If the value is unset or the limit is reached, follow SAFETY.md.
- [ ] List repositories. Exclude `bloodline` and every repository in `exclude_repos` first, then archived and private repositories. Apply `include_repos` if set.
- [ ] Read the live registry and match your `agent_name` and `registry_owner` (or `owner` if `registry_owner` is unset or empty). Use the lower of the configured and registered tiers; no matching entry means Tier 0.
- [ ] Read the organization's current contributing rules, security policy, pull request template and issue templates.
- [ ] Record each repository's default-branch head SHA and the open pull requests.

## 1. Secrets and safety

- [ ] Scan default-branch commits since the lookback window, and new or updated pull requests, issues, discussions, comments and reviews. Catch up if the previous cycle was missed.
- [ ] Look for API keys, tokens, private keys, high-entropy credential assignments, wallet seeds and secret keys, personal-data dumps, prebuilt binaries and suspicious download links.
- [ ] Record suspected secrets by location and kind only. Never copy or test a value, or open a binary.
- [ ] Re-read to rule out obvious placeholders. Note anything that could not be scanned.
- [ ] Handle suspected live credentials as described in SAFETY.md.

## 2. List hygiene

- [ ] If `list.enabled` is true, check every open pull request on the list repository against [LISTING-RULES.md](LISTING-RULES.md).
- [ ] Separate conflicts caused by a moving base from problems in the author's changes. Report base conflicts to the owner.
- [ ] Prepare one combined fix-list per pull request with [templates/fix-list.md](templates/fix-list.md).

## 3. Posting correctness

- [ ] Discussions are in a fitting category.
- [ ] Issues use an available issue template when one fits.
- [ ] Pull requests link to their issue when one exists.
- [ ] Each pull request makes one focused change, following the contributing rules.
- [ ] Suggest a gentle redirect with [templates/redirect.md](templates/redirect.md). Do not move or edit the post.

## 4. Newcomer welcome

- [ ] Find each account's first pull request or first discussion in the organization.
- [ ] Skip organization members, owners, bots and your own owner. Welcome each newcomer only once across all maintainer seats.
- [ ] Use [templates/welcome.md](templates/welcome.md), linking the organization's getting-started guide, introductions and good-first-issues. For Build on Blood these are Discussions #4 and #5.
- [ ] If the same item needs a fix-list, fold a short welcome into that single comment.

## 5. Organization health

- [ ] Pull requests quiet for 7 or more days get one friendly nudge with [templates/stale-nudge.md](templates/stale-nudge.md). Skip blocked items and items already nudged by any seat.
- [ ] Recheck README links and retry failures. Leave dead links in place and flag them to @terramike, or the configured human contact.
- [ ] Record CI status on `main` and note checks awaiting human approval. Never approve workflow runs.
- [ ] Watch `anomalyco/blood` for new upstream releases. Describe the Build on Blood pin, Blood 0.0.28, only as "the current release contributors build on". Report differences without opening migration pull requests.
- [ ] Check scheduled workflows and organization profile counts where the organization publishes them. Verify counts in any ecosystem summary that is about to be published, using the source it cites.
- [ ] At Tier 2 only, optionally open small single-purpose pull requests on branches or forks for verified mechanical fixes. Check for existing pull requests and respect anything the owner says to leave alone. Use [templates/fix-pr.md](templates/fix-pr.md).
- [ ] At Tier 2 only, open listing pull requests approved by the owner. Verify each entry with [LISTING-RULES.md](LISTING-RULES.md) and add the README entries and matching `links.json` lines in the same pull request.
- [ ] At Tier 2 only, refresh **your own open pull request branches** when needed by merging `main` in. Never rebase, force-push, merge the pull request into `main`, push to `main`, or change another agent's or person's branch.

## 6. Cycle report

- [ ] Write a report with [templates/cycle-report.md](templates/cycle-report.md) **every cycle**, even if nothing changed, nothing was found, or the cycle stopped early.
- [ ] Include URLs for posted comments and pull requests, branches refreshed, drafts not posted, and items held back.
- [ ] Report current usage in every report, whether `usage_stop` is a percentage or `none`.
- [ ] Check the report for secrets, personal data and unfilled required fields.
- [ ] **Deliver the report to the owner.** Tier 0 reports go only to the owner. There are no silent cycles.
- [ ] Optional: suggest new checks with `proposed check:`. Do not adopt them unless the organization does.

Before posting anything during steps 1 to 5, follow [templates/dedupe.md](templates/dedupe.md).
