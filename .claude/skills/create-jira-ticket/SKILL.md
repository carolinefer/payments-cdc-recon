---
name: create-jira-ticket
description: Draft and create a well-formed Jira ticket (story, task, bug, spike, data incident or epic) following common industry practice — clear title, context, acceptance criteria, Definition of Ready check — then create it through the Atlassian MCP connector, the Jira REST API, or hand back paste-ready text. Use when the user asks to "create / open / file / raise / write a Jira ticket / issue / story / bug", turn a finding, TODO, failing test or conversation into a ticket, or log follow-up work.
---

# Create a Jira ticket

Write the ticket the way well-run engineering teams do (Atlassian's own
guidance, New Relic's agile handbook, Lullabot, FOLIO and similar public
playbooks converge on the same rules):

1. **The title carries the ticket.** Most people only ever read the title in a
   board or a search result. It must say *what* and *where* without opening it.
2. **Write for the person who will do the work**, not for yourself. Assume they
   were not in the conversation.
3. **One ticket, one outcome.** If it needs "and" in the title, it's two tickets
   (or an epic with children).
4. **Acceptance criteria are the contract.** Each one is a yes/no, testable
   statement. No criteria → not ready.
5. **Separate the problem from the solution.** Describe the need and the
   evidence; suggest an approach under its own heading so it stays negotiable.
6. **Link, don't paste.** Link PRs, dashboards, logs, docs and related tickets;
   paste only the short excerpt that proves the point.
7. **Never put secrets, credentials, customer PII or full card/account numbers
   in a ticket.** Redact (`****1234`) and link to a secured location instead.

## Workflow

### 1. Gather the facts

From the user's request, the conversation and the repo (git log, diffs, test
output, file paths), collect:

| Field | Required | Notes |
|---|---|---|
| Project key | yes | e.g. `PAY`. Ask if unknown; remember it for the session. |
| Issue type | yes | Pick with the table below. |
| Summary (title) | yes | See *Writing the title*. |
| Description | yes | Use the matching template in `references/templates.md`. |
| Acceptance criteria | yes for Story/Task/Bug | Checklist or Given/When/Then. |
| Priority | yes for Bug/Incident | See `references/field-guide.md`. Don't invent one for stories — leave the project default. |
| Labels / Components | if known | Reuse existing ones; don't invent new taxonomies. |
| Parent / Epic | if known | |
| Links | if any | blocks / is blocked by / relates to / duplicates. |
| Assignee, sprint, estimate | no | Leave empty unless the user says. Teams assign and estimate in refinement. |

Ask the user **only** for what you cannot infer (usually project key, and
priority for a bug). Ask everything in one message, not one question at a time.

### 2. Choose the issue type

| Situation | Type |
|---|---|
| New user- or business-facing capability | **Story** |
| Technical work with no direct user-visible change (refactor, upgrade, infra, CI) | **Task** |
| Something worked or was specified one way and now behaves differently | **Bug** |
| Time-boxed investigation whose output is a decision or a doc, not code | **Spike** (often a Task with label `spike`) |
| Data is wrong, late or missing in production (pipeline, reconciliation, reports) | **Bug** using the *Data incident* template |
| Body of work too large for one sprint, split into children | **Epic** |

If the project uses different names (e.g. "Improvement", "Technical Debt"),
use the project's names — check with `search`/`createmeta` or ask.

### 3. Writing the title

Pattern: **`[Area] Verb + object + qualifier`** — imperative for work,
symptom-first for bugs.

- Good: `[dbt] Add unique test on fct_reconciliation.settlement_id`
- Good: `[Airflow] Daily recon DAG fails when settlement file arrives after 06:00 UTC`
- Good: `[Snowpipe] Spike: evaluate Snowpipe Streaming vs. file-based auto-ingest`
- Bad: `Fix bug`, `Recon issue`, `Look into Snowflake`, `Tests`

Keep it under ~80 characters, no trailing period, no ticket-type prefix
("Bug:") — the issue type already says that.

### 4. Draft the description

Open `references/templates.md` and fill the template for the chosen type.
Rules:

- Delete sections that don't apply rather than writing "N/A".
- Put concrete evidence in: exact error message, file path with line
  (`dbt/models/marts/fct_reconciliation.sql:42`), commit SHA, PR URL, query,
  row counts, dates with timezone.
- Bugs must have **steps to reproduce, expected vs. actual, environment**.
  If you can't reproduce, say so explicitly.
- Write acceptance criteria that a reviewer can tick without asking you.
  Prefer measurable statements ("break rate alert fires when > 0.5%") over
  vague ones ("alerting works").
- Add an **Out of scope** line whenever scope creep is likely.

### 5. Definition of Ready check

Before showing the draft, check it against `references/field-guide.md` →
*Definition of Ready* (INVEST for stories). Fix gaps yourself where you can;
list remaining open questions in the ticket under **Open questions** rather
than blocking.

### 6. Show the draft and confirm

Creating a ticket is visible to the whole team, so **always show the full
draft (type, project, title, fields, description) and get an explicit go-ahead
before creating it**, unless the user already said to create it without
review. Check for duplicates first when you can (step 7, `search`).

### 7. Create it — pick the first route that works

**A. Atlassian MCP connector** (preferred when connected). Look for tools
named like `createJiraIssue`, `getVisibleJiraProjects`,
`searchJiraIssuesUsingJql`, `getJiraIssueTypeMetaWithFields` (load with
ToolSearch, e.g. `+jira create`). These accept Markdown descriptions. Use the
JQL search tool for the duplicate check. If no Jira connector exists, you may
suggest the user connect the Atlassian connector.

**B. Jira REST API via `scripts/jira.py`** when these env vars are set:

- `JIRA_BASE_URL` — e.g. `https://yourcompany.atlassian.net`
- Jira Cloud: `JIRA_EMAIL` + `JIRA_API_TOKEN`
  (token from https://id.atlassian.com/manage-profile/security/api-tokens)
- Jira Server / Data Center: `JIRA_PAT` (personal access token)

```bash
# duplicate check
python3 .claude/skills/create-jira-ticket/scripts/jira.py search \
  'project = PAY AND statusCategory != Done AND text ~ "settlement file late"'

# list issue types / required fields for a project
python3 .claude/skills/create-jira-ticket/scripts/jira.py meta PAY

# create (description file is Jira wiki markup — see field-guide.md)
python3 .claude/skills/create-jira-ticket/scripts/jira.py create \
  --project PAY --type Bug \
  --summary "[Airflow] Daily recon DAG fails when settlement file arrives after 06:00 UTC" \
  --description-file /path/to/description.txt \
  --priority High --labels reconciliation,airflow --components Pipeline \
  --parent PAY-120 --dry-run
```

Run with `--dry-run` first, then without it. Write the description file to the
scratchpad, never into the repo. Never print, echo or commit tokens. In a
cloud session where `*.atlassian.net` is not in the network allowlist, the
call will be refused by the proxy: tell the user the host needs allowing and
that the API token should be added as an environment network secret, not
pasted in chat.

**C. Fallback — paste-ready output.** If neither route is available, output
the final ticket as a single Markdown block (title on the first line, then
fields, then description) the user can paste into Jira's editor, which accepts
Markdown. Say plainly that the ticket was **not** created.

### 8. Report back

Give the issue key and URL (`<base>/browse/PAY-123`), and one line on anything
you left for the team (open questions, no estimate, no assignee). If the
ticket came from code in this repo, offer to reference the key in the branch
name or commit message (`PAY-123: ...`), which is how Jira's dev panel links
work.

## Splitting large work

If the request is bigger than ~one sprint for one person, propose an **Epic**
with child stories/tasks, sliced **vertically** (each child delivers something
testable end-to-end) rather than by layer ("do the SQL", "do the DAG"). Show
the breakdown as a list of titles for approval before creating anything, then
create the epic first and pass its key as `--parent` for the children.
