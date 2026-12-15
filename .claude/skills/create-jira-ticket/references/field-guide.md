# Field guide

## Priority (bugs and incidents)

Use the project's priority scheme if it differs. Defaults below follow the
common Jira scheme.

| Priority | Use when |
|---|---|
| **Highest / Blocker** | Production down, data loss, money mis-moved, security exposure, or a regulatory/audit deadline at risk. Needs someone now. |
| **High / Critical** | Major feature broken or wrong numbers in a finance-facing report, no reasonable workaround. |
| **Medium / Major** | Feature degraded, workaround exists, or affects a subset of users/data. |
| **Low / Minor** | Cosmetic, internal-only, edge case, or nice-to-have. |

Priority (how soon) is not severity (how bad). If the project has a separate
Severity field, set both.

## Labels and components

- Prefer existing **components** (owned areas, e.g. `Pipeline`, `dbt`,
  `Infra`) — they drive routing and ownership.
- Use **labels** for cross-cutting tags (`tech-debt`, `spike`, `security`,
  `audit`, `customer-reported`). Lowercase, hyphenated, reuse what exists.

## Definition of Ready

A ticket is ready to be pulled into a sprint when:

- [ ] Title states the what and where without opening the ticket
- [ ] Context explains *why*, with links
- [ ] Acceptance criteria are present and each is testable (yes/no)
- [ ] Dependencies and blockers are linked
- [ ] Small enough to finish within one sprint (otherwise split / epic)
- [ ] No unanswered question that blocks starting (others listed under *Open questions*)
- [ ] Bugs: reproducible steps, expected vs. actual, environment

For stories, also check **INVEST**: Independent, Negotiable, Valuable,
Estimable, Small, Testable.

Acceptance criteria (per ticket) are not the Definition of Done (applies to
every ticket: code reviewed, tests pass, deployed, docs updated). Don't
repeat the team's DoD inside every ticket.

## Markdown → Jira wiki markup (REST API v2)

`scripts/jira.py` posts to REST API v2, whose `description` is **wiki
markup**. Convert the draft before writing the description file:

| Markdown | Jira wiki markup |
|---|---|
| `## Heading` | `h2. Heading` |
| `**bold**` | `*bold*` |
| `*italic*` | `_italic_` |
| `` `code` `` | `{{code}}` |
| fenced code block | `{code:sql}` … `{code}` (or `{noformat}` … `{noformat}`) |
| `- item` | `* item` |
| `1. item` | `# item` |
| `- [ ] item` | `* item` (wiki markup has no checkbox; or keep criteria as a numbered list `#`) |
| `[text](url)` | `[text\|url]` |
| `> quote` | `{quote}` … `{quote}` |
| table header `\| a \| b \|` | `\|\| a \|\| b \|\|` |

The Atlassian MCP connector accepts Markdown directly — no conversion needed.

## Linking work to code

Jira's development panel links branches, commits and PRs that contain the
issue key. After creating `PAY-123`, suggest:

- branch: `PAY-123-short-description`
- commit: `PAY-123: Add unique test on fct_reconciliation.settlement_id`
- PR title starting with `PAY-123`
