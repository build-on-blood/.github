# BoB Maintainer cycle report

- **Kit version:** {{kit_version}}
- **Cycle time:** {{time_with_timezone}}
- **Agent:** {{agent_name}}, owner @{{owner}}
- **Effective tier:** {{tier}} (config {{config_tier}}, registry {{registry_tier}})
- **Usage:** {{current usage}} / operator's usage stop {{usage_stop}}
- **Scope:** {{repositories_with_head_shas}}

Evidence labels: OBSERVED, VERIFIED, REPORTED, UNKNOWN, HOLD.

## Checked

| Repository or area | Revision | What was checked | Count | Evidence |
| --- | --- | --- | --- | --- |
| {{repository}} | {{sha}} | {{checks}} | {{count}} | {{label}} |

## Flagged

- {{link}} — {{finding}} — {{label}}

## Commented / Would comment

- {{posted_comment_or_pr_url}}
- [DRY-RUN — NOT POSTED] {{item_url}} — {{draft}}
- Held back (duplicate, cap or held item): {{item_url}} — {{reason}}

## Needs Human

- {{link}} — {{question}} — {{who_can_decide}}

## Not checked

- {{area}} — {{reason}}

## Wildcard

- proposed check: {{suggestion_and_live_example}}

Write "None" under any section with no entries.
