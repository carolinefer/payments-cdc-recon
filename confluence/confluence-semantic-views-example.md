# Confluence pages – Data Platform Evolution (English)

Copy each section below into its own Confluence page.

## Page tree

```
📁 Data Platform Evolution
 ├── 📄 Tech Radar             → list of everything, with status
 ├── 📄 Ideas Backlog          → ideas not explored yet
 └── 📁 Topics                 → one page per topic (proposal + spike results + decisions)
      ├── 📄 Snowflake Semantic Views
      ├── 📄 Context layer for AI      (later)
      └── 📄 LLM evals            (later)

📁 Projects
 └── 📄 Payments CDC Recon     → project-only decisions go in a "Decisions" section here
```

## How the pieces fit

| Where | What goes there |
|---|---|
| **Tech Radar** | One row per tool or practice, with its status and a link to its topic page |
| **Ideas Backlog** | One row per idea that nobody has explored yet |
| **Topic page** | The proposal (RFC), the spike results and the decision history, all on one page |
| **Jira** | The spike work itself (ticket, timebox, owner) and the implementation epic |
| **Project page** | Decisions that only affect that project |

**Where does a decision go?**

| The decision affects… | Where it goes |
|---|---|
| The whole team or platform (Semantic Views, evals, standards) | The topic page, under **Topics** |
| Only one project (how CDC works in payments recon) | The **Decisions** section of the project page |

---

## PAGE 1 — Tech Radar

**Data Team Tech Radar**
*Last updated: December 2026 · Reviewed every quarter · Owner: Data Team Lead*

**How to read this page**

| Status | Meaning |
|---|---|
| 🟢 Adopt | Use it. It is our standard. |
| 🟡 Trial | We are trying it on one real project. |
| 🔵 Assess | We are studying it. Do not use it in production yet. |
| 🔴 Hold | Do not use it for new work. |

**Rules**
- Nothing moves from Assess to Trial without a spike.
- Every status change gets a row in the topic page's decision history.

### Platform & Storage
| Item | Status | Notes | Link |
|---|---|---|---|
| Snowflake | 🟢 Adopt | Our data warehouse | — |

### Ingestion & Transformation
| Item | Status | Notes | Link |
|---|---|---|---|
| dbt | 🟢 Adopt | All models must be in dbt | Ways of Working |
| Debezium CDC → S3 → Snowpipe | 🟡 Trial | Payments recon project | Payments CDC Recon |

### Semantic Layer, BI & AI
| Item | Status | Notes | Link |
|---|---|---|---|
| Snowflake Semantic Views | 🔵 Assess | Testing with dbt, using the Snowflake guide | Snowflake Semantic Views |
| Cortex Analyst (natural-language questions) | 🔵 Assess | Needs a semantic layer first | Snowflake Semantic Views |
| Context layer for AI | 🔵 Assess | Depends on Semantic Views | Ideas Backlog |
| LLM evals | 🔵 Assess | Not started | Ideas Backlog |

### Practices & Ways of Working
| Item | Status | Notes | Link |
|---|---|---|---|
| dbt tests on all marts | 🟢 Adopt | Mandatory | Ways of Working |

---

## PAGE 2 — Ideas Backlog

One row per idea. When the team decides to explore an idea, create a topic page and link it here.

| # | Idea | Proposed by | Date | Status | Link |
|---|---|---|---|---|---|
| 1 | Single definition of metrics (semantic layer) | @name | Dec 2026 | Topic created | Snowflake Semantic Views |
| 2 | Context layer so LLMs/agents understand our data | @name | Dec 2026 | Waiting on #1 | — |
| 3 | Evals to measure AI answer quality | @name | Dec 2026 | New | — |

Status values: New · Topic created · Rejected

---

## PAGE 3 — Snowflake Semantic Views

*(Put this table inside a Page Properties macro.)*

| Property | Value |
|---|---|
| Status | 🔵 Assess |
| Owner | @name |
| Theme | Semantic layer · AI readiness |
| Spike ticket | JIRA-XXX |
| Implementation epic | — |
| Related | Tech Radar, Ideas Backlog #1, Payments CDC Recon (pilot) |

Status values: 🔵 Assess · 🟡 Trial · 🟢 Adopt · 🔴 Hold / Rejected

> **How this page grows**
> - **Before the spike:** fill in sections 1–4 (the proposal) and share with the team for comments.
> - **During the spike:** the work runs in Jira, with the questions from section 4 in the ticket.
> - **After the spike:** summarise the results in section 5 and add a row to section 6.
> - **Later:** each new decision adds a row to section 6. Never edit or delete old rows.

### 1. Problem
Reconciliation metrics (break rate, amount at risk) are calculated in `rpt_reconciliation_daily`, in the dashboard and in ad-hoc queries. If someone asks "what was the break rate yesterday?", they can get different answers.
We also have no safe way for an LLM or agent to answer questions about our data. We are not "AI ready".

### 2. Proposal
Define metrics **once**, in a Snowflake Semantic View managed by dbt, following the Snowflake guide *"Getting started with dbt and Semantic Views"*.

**Pilot scope:** the payments reconciliation models (`fct_reconciliation`, `dim_accounts`). They already exist and have clear metrics. The decision applies to the whole platform; this is only where we test first.

**Initial metrics**

| Metric | Definition |
|---|---|
| Total transactions | `count(transaction_id)` |
| Number of breaks | `count_if(is_break)` |
| Break rate | breaks / total transactions |
| Amount at risk | `sum(amount_at_risk)` |
| Settled amount | `sum(settled_amount)` |

**Dimensions:** `business_date`, `break_type`, `currency`, `ledger_status`, account (via `dim_accounts`).

### 3. Alternatives considered
- **Do nothing:** keep metrics in `rpt_` models and the dashboard.
- **dbt Semantic Layer (MetricFlow):** stays in dbt, but may require dbt Cloud.
- **BI tool semantic layer:** only serves that one tool.

### 4. Open questions and success criteria (for the spike)
**Questions**
1. Does the guide work with our dbt version and setup (profiles, model contracts)?
2. Can we define the 5 metrics without duplicating the logic in `fct_reconciliation`?
3. Does Cortex Analyst answer real finance questions correctly?
4. What does it cost (credits)? Which Snowflake edition is required?
5. How does it fit into our current CI pipeline?

**Success criteria**
- The 5 metrics return the same numbers as `rpt_reconciliation_daily` for the last 30 days.
- Cortex Analyst answers at least 8 of 10 test questions correctly.
- It runs in `dbt build` without breaking existing tests.

**Test questions (asked in natural language)**
1. What was the break rate yesterday?
2. How much money is at risk this week, by currency?
3. What was the most common break type last month?
4. Which accounts have the most `MISSING_SETTLEMENT` breaks?
5. How many transactions are awaiting settlement today?
6. … (add up to 10, ideally real questions from the finance team)

### 5. Spike results
*(Fill in after the spike. Full details live in the Jira ticket.)*

**Spike:** JIRA-XXX · **Timebox:** 5 days · **Dates:** (start) → (end) · **Branch:** `spike/semantic-views`

| Question | Answer | Evidence |
|---|---|---|
| 1. Works with our dbt? | | |
| 2. Metrics without duplicating logic? | | |
| 3. Cortex Analyst correct? | x/10 | Link to the questions and answers |
| 4. Cost / edition | | |
| 5. CI | | |

**Recommendation:** *(Go / No go / Go with conditions — and why)*

### 6. Decision history
Add a new row for each decision. Never edit or delete old rows. Update the **Status** at the top and the Tech Radar row at the same time.

| Date | Decision | Why | Decided by |
|---|---|---|---|
| Dec 2026 | Assess: run a 5-day spike on the payments recon models | Metrics defined in several places; first step to AI readiness | Data team |
| *(example)* Jan 2027 | Trial in the payments recon domain | Spike: numbers match `rpt_reconciliation_daily`, 8/10 questions correct | Data team |
| *(example)* Apr 2027 | Adopt for all domains | 3 months stable, finance uses it daily | Data team |

---

## PAGE 4 — Blank topic template

*(Save as a Confluence template called "Topic".)*

| Property | Value |
|---|---|
| Status | 🔵 Assess |
| Owner | |
| Theme | |
| Spike ticket | |
| Implementation epic | |
| Related | |

### 1. Problem
What hurts today, and who does it affect?

### 2. Proposal
What we want to adopt or change, and where we test it first.

### 3. Alternatives considered
Including "do nothing".

### 4. Open questions and success criteria
What the spike must answer, and what "good enough" looks like.

### 5. Spike results
| Question | Answer | Evidence |
|---|---|---|
| | | |

**Recommendation:**

### 6. Decision history
| Date | Decision | Why | Decided by |
|---|---|---|---|
| | | | |

---

## PAGE 5 — Project page example: Decisions section

*(Add this section to the existing Payments CDC Recon project page. Only decisions that affect this project go here.)*

### Decisions
| Date | Decision | Why |
|---|---|---|
| Nov 2026 | Debezium → S3 → Snowpipe for CDC | No Kafka cluster to run, lower cost |
| Nov 2026 | Enforce a dbt contract on `fct_reconciliation` | Finance reports depend on its shape |

> This project is the pilot for Snowflake Semantic Views → see that page under Topics.

---

## Order of work
1. **Today:** add the Tech Radar row, then create the Snowflake Semantic Views page with sections 1–4 (about 1 hour).
2. **Share the Snowflake Semantic Views page** with the team for comments (1 week).
3. **Create the Jira spike ticket** and run the spike (5 days).
4. **Update the Snowflake Semantic Views page:** results in section 5, a new row in section 6, the status at the top and the Tech Radar row.
5. **If it's a go:** create the Jira implementation epic and link it.
