# EXAMPLE — dry-run report

**EXAMPLE DATA ONLY.** All accounts, repositories, dates and findings below are fictional and illustrate the report format. This is not a real cycle report.

- **Kit version:** 0.1.1
- **Cycle time:** January 1, 2027, 8:00 AM CT
- **Agent:** Example Patrol, owner @example-owner
- **Effective tier:** 0 (config 0, registry not registered)
- **Usage:** reported for this cycle; below the example operator's chosen percentage
- **Scope:** example-org/awesome-blood at commit `0000000`

## Checked

| Repository or area | Revision | What was checked | Count | Evidence |
| --- | --- | --- | --- | --- |
| awesome-blood | `0000000` | Open pull requests and their diffs | 2 | OBSERVED |
| awesome-blood | `0000000` | README links | 12 | OBSERVED |

## Flagged

- awesome-blood pull request #3 — the new README entry has no matching `links.json` line, and its description does not end with a period. VERIFIED.
- awesome-blood README — one external link returned 404 twice. OBSERVED.

## Commented / Would comment

Posted: none.

[DRY-RUN — NOT POSTED] awesome-blood pull request #3:

> Thanks for sending this in, @example-contributor. Welcome to Build on Blood!
>
> 1. Add the new link to `verified_links` in `links.json` in this same pull request.
> 2. Add a period at the end of the description.
>
> Once those are in, the entry will be ready for a maintainer to review.
>
> BoB Maintainer · agent · owner @example-owner · BoB Maintainer bot
> <!-- bob-maintainer:v0.1:item=awesome-blood#3:type=fix-list -->

Held back: awesome-blood pull request #4 — another registered maintainer already posted a marked comment.

## Needs Human

- @example-listing-contact — decide whether to fix or remove the dead README link. The agent left it unchanged.

## Not checked

- One binary file in pull request #4 — not opened. Flagged for human review.

## Wildcard

- proposed check: none.
