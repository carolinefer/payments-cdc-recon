# Confluence pages – Data Platform Evolution (English)

Copy each section below into its own Confluence page.

## Page tree

```
📁 Data Platform Evolution
 ├── 📄 Tech Radar          → summary of every tool and practice, each row links to its ADR
 ├── 📄 Ideas Backlog       → ideas that have no ADR yet
 ├── 📁 Decisions (ADRs)    → index page + one child page per ADR
 │    ├── 📄 ADR template
 │    ├── 📄 ADR-001: Expose dbt documentation to Snowflake, Sigma, Claude and Confluence
 │    └── 📄 ADR-002: Snowflake Semantic Views as our semantic layer
 └── 📄 Decision Log        → one table for small decisions that don't need an ADR
```

## How it works

| Step | What happens | Where |
|---|---|---|
| 1. Idea | Someone adds a row | Ideas Backlog |
| 2. Proposal | Write an ADR with status **Proposed** (this replaces an RFC) | Decisions |
| 3. Discussion | The team comments on the ADR page; the author edits it and adds a line to "Revision history" | Decisions |
| 4. Spike | The tests run in a Jira ticket; results go into the ADR's "Open points" | Jira + Decisions |
| 5. Decision | Status changes to **Accepted** (or Rejected) | Decisions + Tech Radar |
| 6. Build | Implementation epic | Jira |
| 7. Later changes | Scope grew → dated **Amendment**. Decision reversed → **new ADR** that supersedes the old one | Decisions |

**Rules**
- One ADR = one decision.
- ADRs are numbered `ADR-NNN` (three digits), in order, and a number is never reused.
- While an ADR is **Proposed**, edit it freely and record each change in "Revision history".
- Once an ADR is **Accepted**, never rewrite it. Add an Amendment or write a new ADR.
- Small, easy-to-reverse decisions go in the Decision Log, not in an ADR.

---

## PAGE 1 — Tech Radar

**Data Team Tech Radar**
*Last updated: December 2026 · Reviewed every quarter · Owner: BI team*

| Status | Meaning |
|---|---|
| 🟢 Adopt | Use it. It is our standard. |
| 🟡 Trial | We are trying it on one real project. |
| 🔵 Assess | We are studying it. Do not use it in production yet. |
| 🔴 Hold | Do not use it for new work. |

**Rules**
- Nothing moves from Assess to Trial without an ADR in status Accepted.
- Every status change is backed by an ADR or a Decision Log row.

### Platform & Storage
| Item | Status | Notes | Link |
|---|---|---|---|
| Snowflake | 🟢 Adopt | Our data warehouse | — |

### Ingestion & Transformation
| Item | Status | Notes | Link |
|---|---|---|---|
| dbt | 🟢 Adopt | All models must be in dbt | Ways of Working |

### Semantic Layer, BI & AI
| Item | Status | Notes | Link |
|---|---|---|---|
| dbt docs published to Snowflake, Sigma, Claude and Confluence | 🔵 Assess | Hybrid option, driven by dbt artifacts | ADR-001 |
| Snowflake Semantic Views | 🔵 Assess | Testing with dbt, using the Snowflake guide | ADR-002 |
| Cortex Analyst (natural-language questions) | 🔵 Assess | Needs a semantic layer first | ADR-002 |
| Context layer for AI | 🔵 Assess | Depends on ADR-002 | Ideas Backlog |
| LLM evals | 🔵 Assess | Not started | Ideas Backlog |

### Practices & Ways of Working
| Item | Status | Notes | Link |
|---|---|---|---|
| dbt tests on all marts | 🟢 Adopt | Mandatory | Ways of Working |
| ADRs for decisions | 🟡 Trial | Starting with ADR-001 and ADR-002 | Decisions |

---

## PAGE 2 — Ideas Backlog

One row per idea. When the team decides to explore an idea, write an ADR (status Proposed) and link it here.

| # | Idea | Proposed by | Date | Status | Link |
|---|---|---|---|---|---|
| 1 | Make dbt documentation visible outside the repo | @name | Nov 2026 | ADR written | ADR-001 |
| 2 | Single definition of metrics (semantic layer) | @name | Dec 2026 | ADR written | ADR-002 |
| 3 | Context layer so LLMs/agents understand our data | @name | Dec 2026 | Waiting on ADR-002 | — |
| 4 | Evals to measure AI answer quality | @name | Dec 2026 | New | — |

Status values: New · ADR written · Rejected

---

## PAGE 3 — Decisions (ADRs) — index page

**Architecture Decision Records**

This page lists the decisions behind how our data platform is built: the ones that are expensive to reverse, or that a future reader would otherwise have to reconstruct. An ADR records the context, the options we weighed, what we chose and what it costs.

An ADR is a dated record, not living documentation. When the world changes, write a new ADR that supersedes the old one, or, if the decision still holds and only its scope grew, add a dated amendment.

### Status values
| Status | Meaning |
|---|---|
| Proposed | Written, under discussion, not yet in force. This is our proposal (RFC). |
| Accepted | In force. |
| Rejected | Discussed and not adopted. Kept for the record. |
| Superseded | Replaced by a later ADR (named in the header). |
| Deprecated | No longer in force, with no direct replacement. |

### Index
*(Newest last. Or replace this table with a Page Properties Report on the label `adr`.)*

| Number | Title | Status | Date | Owner | Tags |
|---|---|---|---|---|---|
| ADR-001 | Expose dbt documentation to Snowflake, Sigma, Claude and Confluence | Proposed | 2026-11-18 | BI team | dbt, documentation, sigma, claude, confluence |
| ADR-002 | Snowflake Semantic Views as our semantic layer | Proposed | 2026-12-16 | BI team | semantic-layer, snowflake, dbt, ai |

### How to add an ADR
1. Copy the **ADR template** page. Name it `ADR-NNN: <short title>`, where `NNN` is the next unused number in the index.
2. Fill in the header table and the sections. Status starts as **Proposed**.
3. Add the label `adr` and a row to the index above.
4. Share it with the team for comments.

### How to change an ADR
- **While Proposed:** edit it, and add a dated line to "Revision history".
- **Accepted, and the decision still holds but its scope grew:** add a dated subsection under "Amendments". Do not change the original text.
- **Accepted, and the decision is reversed or replaced:** write a new ADR. Set the old one to **Superseded**, and name the new one in both headers and in the index.

---

## PAGE 4 — ADR template

*(Save as a Confluence template called "ADR". Put the header table inside a Page Properties macro.)*

# ADR-NNN: <short title of the decision>

| Field | Value |
|---|---|
| Status | Proposed |
| Date | YYYY-MM-DD |
| Owner | <team or person> |
| Deciders | <team or people> |
| Related ticket | <Jira epic or story> |
| Related tasks | <Jira tasks, including the spike> |
| Tags | <comma-separated> |
| Supersedes / Superseded by | — |

## 1. Context
What forced a decision? The situation, the constraints, and what breaks if nothing is decided. Two or three paragraphs at most.

## 2. Decision drivers
- <what the solution must do or respect>

## 3. Options considered
**Option A: <name>.** <one line>
- Advantage:
- Disadvantage:

**Option B: <name>.** <one line>
- Advantage:
- Disadvantage:

**Option C: <name> (chosen).** <one line>

Always include "do nothing" if it is a real option.

## 4. Decision
We choose Option <X>, because <justification>.

## 5. Consequences
**Positive**
-

**Negative**
-

## 6. Guardrail alignment
How the solution follows company rules (code location, secrets, approved tools, access).

## 7. Open points
Questions to answer before the ADR can be Accepted. A spike answers them; put the results here.

| # | Question | Answer | Evidence |
|---|---|---|---|
| 1 | | | |

## 8. Revisit trigger
Review this decision if:
-

## Revision history
*(While Proposed.)*
- YYYY-MM-DD, proposed.

## Amendments
*(Only after Accepted. One dated subsection per amendment.)*

## Links
-

---

## PAGE 5 — ADR-002: Snowflake Semantic Views as our semantic layer

| Field | Value |
|---|---|
| Status | Proposed |
| Date | 2026-12-16 |
| Owner | BI team |
| Deciders | BI team |
| Related ticket | DAB-XXXX (epic) |
| Related tasks | DAB-XXXX (spike) |
| Tags | semantic-layer, snowflake, dbt, cortex-analyst, ai |
| Supersedes / Superseded by | — |

## 1. Context
Metrics are calculated in several places: dbt reporting models, dashboards and ad-hoc queries. When someone asks "what was the break rate yesterday?", they can get different answers depending on where they look.

We also have no safe way for an LLM or agent to answer questions about our data. Claude has no agreed metric definitions to rely on. We are not "AI ready".

ADR-001 makes our documentation visible. This ADR goes one step further: it defines the metrics themselves once, in a form that both BI tools and AI can query.

## 2. Decision drivers
- One definition of each metric, used by BI and AI.
- The definitions live in the dbt repo, next to the models, and go through code review.
- Uses Snowflake features we already pay for. No new hosting.
- The team can maintain it after the build.

## 3. Options considered
**Option A: Do nothing.** Keep metrics in reporting models and dashboards.
- Advantage: no work.
- Disadvantage: different answers keep appearing. AI has nothing reliable to query.

**Option B: dbt Semantic Layer (MetricFlow).**
- Advantage: stays in dbt.
- Disadvantage: may require dbt Cloud. Snowflake-native AI tools may not read it.

**Option C: BI tool semantic layer.**
- Advantage: quick to set up in the BI tool.
- Disadvantage: only serves that one tool.

**Option D: Snowflake Semantic Views managed by dbt (proposed).** Define semantic views in the dbt repo, following the Snowflake guide *"Getting started with dbt and Semantic Views"*. Pilot on one domain first.

## 4. Decision
*(Proposed.)* We propose Option D, piloted on one domain. Final decision after the spike answers the open points below.

**Pilot scope (example):** payments reconciliation (`fct_reconciliation`, `dim_accounts`).

| Metric | Definition |
|---|---|
| Total transactions | `count(transaction_id)` |
| Number of breaks | `count_if(is_break)` |
| Break rate | breaks / total transactions |
| Amount at risk | `sum(amount_at_risk)` |
| Settled amount | `sum(settled_amount)` |

Dimensions: `business_date`, `break_type`, `currency`, `ledger_status`, account.

## 5. Consequences
**Positive**
- One definition of each metric. BI and AI give the same answer.
- First concrete step to AI readiness (context layer, evals).

**Negative**
- A new Snowflake feature to learn and maintain.
- Metric changes must go through the dbt repo and review.
- Possible extra Snowflake credits (see open point 4).

## 6. Guardrail alignment
- Code location: company GitHub org only, in the dbt repo.
- Secrets: approved vault only.
- AI access: through approved tools only.

## 7. Open points
To be answered by the spike (DAB-XXXX, 5 days, sandbox schema).

**Success criteria**
- The pilot metrics return the same numbers as the current reporting model for the last 30 days.
- Cortex Analyst answers at least 8 of 10 real business questions correctly.
- It runs in `dbt build` without breaking existing tests.

| # | Question | Answer | Evidence |
|---|---|---|---|
| 1 | Does the guide work with our dbt version and setup? | | |
| 2 | Can we define the metrics without duplicating model logic? | | |
| 3 | Does Cortex Analyst answer real questions correctly? | x/10 | link |
| 4 | What does it cost? Which Snowflake edition is required? | | |
| 5 | How does it fit our CI? | | |

**Test questions:** What was the break rate yesterday? · How much money is at risk this week, by currency? · What was the most common break type last month? · Which accounts have the most `MISSING_SETTLEMENT` breaks? · … (up to 10, ideally real questions from business users)

## 8. Revisit trigger
Review this decision if:
- Cortex Analyst accuracy drops below 80% on the test questions, or
- Snowflake cost for semantic views exceeds the agreed budget, or
- Snowflake changes or deprecates the feature.

## Revision history
- 2026-12-16, proposed.

## Amendments
*(None yet.)*

## Links
- ADR-001: Expose dbt documentation to Snowflake, Sigma, Claude and Confluence
- Snowflake guide: *Getting started with dbt and Semantic Views*
- Jira: DAB-XXXX

---

## PAGE 6 — Decision Log (small decisions)

For decisions that are worth recording but too small for an ADR: easy to reverse, local to one model or project. Routine changes need no entry; the PR description is enough.

| Date | Area | Decision | Why | Who |
|---|---|---|---|---|
| 2026-11 | payments-cdc-recon | Debezium → S3 → Snowpipe for CDC | No Kafka cluster to run, lower cost | @name |
| 2026-11 | payments-cdc-recon | Enforce a dbt contract on `fct_reconciliation` | Finance reports depend on its shape | @name |

If a row turns out to be bigger than expected (hard to reverse, affects other teams), write an ADR and link it here.

---

## Order of work
1. **Today:** create the Decisions index page, the ADR template and the Tech Radar. Move ADR-001 into Decisions.
2. **Write ADR-002** (status Proposed) and share it with the team for comments (1 week).
3. **Create the Jira spike ticket** and run the spike (5 days).
4. **Update ADR-002:** answers in "Open points", a line in "Revision history", then status Accepted or Rejected. Update the index and the Tech Radar row.
5. **If accepted:** create the Jira implementation epic and link it in the header.
