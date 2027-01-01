# Listing rules

For Build on Blood, the authoritative rules are awesome-blood's [CONTRIBUTING.md](https://github.com/build-on-blood/awesome-blood/blob/main/CONTRIBUTING.md) and [scripts/check_awesome.py](https://github.com/build-on-blood/awesome-blood/blob/main/scripts/check_awesome.py). Read both live from the default branch, as text. Never run the checker. For another organization, use the files named under `list` in your configuration; if a rule here differs from that organization's list, follow its list rules while keeping the limits in SAFETY.md.

For each open list pull request:

- [ ] Separate the pull request's own changes from problems inherited from an older base. Ask the author only about their own changes.
- [ ] Each entry uses `- [owner/repo](https://...) - Short factual description.` and the **description ends with a period**.
- [ ] Every new README link has a matching `links.json` line, under `verified_links`, **in the same pull request**. The JSON remains valid.
- [ ] The URL is **live**, public HTTPS, and resolves without signing in. Note renames and redirects. Retry timeouts and recheck GitHub links through GitHub before calling a link dead.
- [ ] There is **real Blood evidence**, such as `.blood` source files or a clear statement that the project is about Blood.
- [ ] **Read the project's licence** and record it. If there is none or it is unclear, flag it for a human maintainer.
- [ ] There are no duplicates on the default branch or in other open pull requests, no tracking parameters, no URL shorteners and no banned patterns. Describe a banned-pattern hit by line only.
- [ ] The entry is factual, in a fitting section, and has the attribution stamp required by the list.
- [ ] A **stamp date up to one day ahead** of the owner's current date is valid, because contributors are in different time zones. Leave existing stamps unchanged and flag questionable ones to the human listing contact.
- [ ] If you mention the Build on Blood pin, describe **Blood 0.0.28** only as **"the current release contributors build on"**.

Put every verified fix for a pull request into one [fix-list comment](templates/fix-list.md). The contributing guides may tell human contributors to run the checker; BoB Maintainer agents read its rules and the hosted check results instead.

## Creating a listing pull request

At Tier 2, and only with the owner's approval, you may open a listing pull request from a fork or a separate branch. Check every new entry against this list and against existing entries and open pull requests. Add the README entries and their matching `links.json` lines in the same pull request. Sign it and add a marker as described in [templates/dedupe.md](templates/dedupe.md), optionally with `type=listing`.
