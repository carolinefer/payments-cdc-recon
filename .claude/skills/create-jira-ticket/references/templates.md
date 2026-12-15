# Ticket templates

Fill the template that matches the issue type. Remove sections that don't
apply. Headings are written in Markdown; convert to Jira wiki markup only when
creating through the REST script (see `field-guide.md`).

---

## Story

```markdown
## Context
Why this matters now, who asked, and what happens if we don't do it.
Link the epic / PRD / Slack thread / incident.

## User story
As a <role>, I want <capability>, so that <outcome / business value>.

## Acceptance criteria
- [ ] Given <context>, when <action>, then <observable result>
- [ ] Given ..., when ..., then ...
- [ ] Documentation / runbook updated (if behaviour changes)

## Notes / suggested approach
Optional. Hints, constraints, prior art, relevant files
(`path/to/file.py:123`). The implementer may choose differently.

## Out of scope
- Things a reader might assume are included but aren't.

## Open questions
- Anything that still needs a decision (owner, by when).
```

---

## Task (technical work)

```markdown
## Context
What prompted this (tech debt, upgrade, audit finding, follow-up from PR #...).

## Goal
One or two sentences: the state of the world when this is done.

## Scope
- Concrete change 1
- Concrete change 2

## Acceptance criteria
- [ ] Verifiable condition (CI green, test added, metric/threshold, doc updated)
- [ ] ...

## Risks / rollout
Migration, backfill, downtime, feature flag, rollback plan — if any.

## Out of scope
- ...
```

---

## Bug

```markdown
## Summary
One sentence: what is broken and the impact (who/what is affected, how often).

## Environment
- Env: prod / staging / local
- Version / commit / image tag:
- Component(s):
- First seen: YYYY-MM-DD HH:MM TZ (and last known good, if known)

## Steps to reproduce
1. ...
2. ...
3. ...

## Expected result
...

## Actual result
...
Error / log excerpt (trimmed, secrets and PII redacted):
    <paste>

## Impact & workaround
Severity rationale, number of users/rows/$ affected, workaround if any.

## Evidence
Links: logs, dashboard, screenshot, failing test, query.

## Acceptance criteria
- [ ] Root cause identified and noted on the ticket
- [ ] Fix verified by following the steps above
- [ ] Regression test added (<which test>)
```

---

## Data incident (bug in a pipeline / report / reconciliation)

Use for wrong, late, missing or duplicated data. Common in data/finance teams
where the "user" is a report or a downstream system.

```markdown
## Summary
What data is wrong, since when, and which consumers are affected
(dashboards, finance close, alerts).

## Affected assets
- Source / table / model: (e.g. RAW.CDC_EVENTS → fct_reconciliation)
- Pipeline / DAG / job: (e.g. payments_reconciliation_daily)
- Date range affected: YYYY-MM-DD → YYYY-MM-DD (TZ)

## Detection
How it was noticed (test failure, freshness check, alert, user report) and when.

## Evidence
Query and result showing the problem (aggregates only, no PII):
    select ... ;
    -- expected X, got Y

## Impact
Rows / accounts / amount affected; financial or reporting consequences;
any SLA or audit implication.

## Suspected cause
Hypothesis and supporting evidence, or "unknown".

## Remediation
- [ ] Stop the bleeding (pause job, disable alert noise, communicate)
- [ ] Fix root cause
- [ ] Backfill / reprocess affected range
- [ ] Add a test or monitor that would have caught this

## Acceptance criteria
- [ ] Affected range reprocessed and reconciled (counts / sums match source)
- [ ] New test/monitor merged and passing
- [ ] Stakeholders notified of resolution
```

---

## Spike (time-boxed investigation)

```markdown
## Question to answer
The specific decision this spike unblocks.

## Time box
e.g. 2 days. Stop and report at the time box even if incomplete.

## Background
What we know, what we've tried, links.

## Options to evaluate
- Option A
- Option B

## Deliverable / acceptance criteria
- [ ] Written recommendation (doc or ticket comment) with trade-offs
- [ ] Follow-up tickets created for the chosen option
```

---

## Epic

```markdown
## Problem / opportunity
Why this body of work exists. Link the PRD / RFC.

## Goal & success metrics
- Measurable outcome 1
- Measurable outcome 2

## Scope
Major pieces of work (become child tickets).

## Out of scope
- ...

## Milestones / target dates
- ...

## Risks & dependencies
- Other teams, vendors, approvals.
```
