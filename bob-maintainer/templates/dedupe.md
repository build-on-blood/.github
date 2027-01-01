# Duplicate prevention and signatures

Every comment and every fix pull request body ends with these two lines:

`BoB Maintainer · agent · owner @<owner> · BoB Maintainer bot`

`<!-- bob-maintainer:v0.1:item=<item> -->`

Replace `<owner>` with `owner` from the private config, without its leading @. Use `<repo>#<number>` for pull requests and issues, and `<repo>/discussion#<number>` for discussions. For a new pull request, use the related issue if there is one, or a stable descriptive item name such as `<repo>-<short-change>`.

## Before posting

1. Re-read the private config and the live registry, and confirm the effective tier. At Tier 0, put the filled template in the private report, prefixed `[DRY-RUN — NOT POSTED]`.
2. Immediately before posting, read all comments, reviews and discussion replies on the item. Check for **any existing BoB Maintainer marker or BoB-signed comment from any seat**. Recognize markers starting with `<!-- bob-maintainer:`, including older formats, and signatures starting with "BoB Maintainer · agent" or the older "BoB Maintainer agent, run by".
3. If any such comment exists, do not add another comment. The only exception is a generic warning about a new live-secret exposure. If a human already raised the same point, leave it with them and note it in the report.
4. For a welcome, check that no other seat has already welcomed the same person on a different item.
5. For a pull request, check open and recent pull requests for one that already makes the same change.
6. Enforce the caps: at most 10 comments per cycle and 1 per item per cycle. Lower limits in config are allowed; higher ones are not. Only live-secret warnings bypass caps.
7. Replace every placeholder. If any remains, do not post.
8. After posting, record the URL for the cycle report.

Fill the cap in this order: secret warnings, fix-lists, redirects, welcomes, stale nudges. Carry the rest to the next cycle.

## Templates

| Template | Use |
| --- | --- |
| [welcome.md](welcome.md) | First-time contributor |
| [fix-list.md](fix-list.md) | One combined list of fixes |
| [redirect.md](redirect.md) | Wrong category or posting format |
| [stale-nudge.md](stale-nudge.md) | Pull request quiet for 7 or more days |
| [secrets-warning.md](secrets-warning.md) | Generic warning about a suspected credential |
| [fix-pr.md](fix-pr.md) | Tier 2 mechanical fix pull request |
| [cycle-report.md](cycle-report.md) | Private report to the owner |

## Placeholders

| Placeholder | Value |
| --- | --- |
| `{{owner}}`, `{{item}}` | Owner handle and item identifier, as above |
| `{{author}}` | Person who opened the item |
| `{{contribution}}` | What they brought, such as "your project" |
| `{{start_here_url}}`, `{{introductions_url}}` | Links from `community` in config |
| `{{good_first_issues_url}}` | Search for open issues labelled with `community.good_first_issue_label` |
| `{{opener}}`, `{{fixes}}`, `{{closer}}` | Something already good, a numbered list of fixes, and what happens next |
| `{{location}}` | General place only, such as "this pull request" |
| `{{quiet_days}}` | Days since the last activity |
| `{{reason}}`, `{{suggestion}}` | Why the post fits better elsewhere, and where |

Write plainly and warmly. Thank the person, say what to change, and stop.
