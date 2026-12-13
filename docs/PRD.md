# Product Requirements: Budget Agent

Status: v0.1 (working prototype) · Owner: product · Last updated: 2026-12-13

## 1. Problem
Marketing teams split a fixed budget across ads, creatives and markets using results that are messy: some outcomes are not reported yet, some safety numbers (refunds, uninstalls, late orders) have not settled, caps differ per market, and samples are often small. Spreadsheets hide these problems, and "optimizer" tools rarely explain themselves. Finance and compliance still need to sign off on every dollar.

## 2. Product
A web app where a user uploads their own campaign results, states a budget, a goal and a safety limit, and receives a budget plan that is **checkable line by line**: what to fund, how much, why anything was left out, and what could make the plan wrong.

**Principle: code decides, the model advises.** All money and rule decisions are deterministic. An optional LLM gives a second opinion that cannot change the plan.

## 3. Users
| User | Need |
|---|---|
| Performance marketer | A defensible split of next month's budget in minutes |
| Marketing/finance approver | See the evidence and risks, approve or reject with a note |
| Analyst | Reproducible results from a CSV, exportable plan |

## 4. Goals and non-goals
**Goals (v0.1)**
- Upload CSV, get a plan in under 10 seconds for up to a few thousand rows.
- Never fund data that is unreported, unsettled, ineligible or over the safety limit.
- Explain every exclusion and every risk in plain language.
- Work fully offline from any LLM; AI check is optional.

**Non-goals (v0.1)**
- Live connections to ad platforms; automatic spending of budget.
- Response-curve or multi-touch attribution modelling.
- Multi-user accounts, roles, billing.

## 5. Functional requirements
| ID | Requirement | Status |
|---|---|---|
| F1 | Upload or paste a CSV (`name, group, spend, outcomes, guardrail_bad, guardrail_total, max_spend, group_cap, eligible`); live validation with row-level messages; template and sample download | Done |
| F2 | Settings: budget, goal (lowest cost per outcome / most outcomes / highest net value), optional safety limit with `<=` or `>=`, value and extra cost per outcome for net value | Done |
| F3 | Plan: allocations with amount, cost per outcome, expected outcomes, safety rate; unallocated amount; totals | Done |
| F4 | Rules: skip ineligible, unreported, zero-outcome, unsettled or limit-failing rows; respect per-row caps and shared group caps; exact arithmetic on the safety limit | Done |
| F5 | Risks: thin data, scaling beyond history, statistically uncertain safety rate (Wilson interval), ties, cheaper options held by unsettled data; confidence high/medium/low | Done |
| F6 | "Not funded, and why" list | Done |
| F7 | Optional AI check: model proposes its own split; code verifies; verdict and summary shown; unsupported numbers flagged | Done |
| F8 | Approve or reject with a note; history list; delete | Done |
| F9 | Download plan as CSV | Done |
| F10 | Rerun an analysis after data settles (edit CSV, compare with previous plan) | Planned |
| F11 | Authentication and per-user data | Planned |
| F12 | Connectors (Google Ads, Meta, CRM) | Planned |
| F13 | Response curves / diminishing returns | Planned |

## 6. Non-functional requirements
- **Correctness:** money in `Decimal` with half-even cents; safety limit compared with `Fraction`; the model's output is never used without verification.
- **Privacy:** data stays in a local SQLite file; nothing is sent out unless `GEMINI_API_KEY` is set and the user clicks the AI check.
- **Reliability:** invalid input returns HTTP 422 with readable messages, never a crash; the plan does not depend on the LLM.
- **Maintainability:** layered backend, unit and API tests, CI on every push.

## 7. Success metrics
- Time from upload to approved plan (target: under 5 minutes).
- Share of plans where a human changes nothing before approving.
- Rule violations in approved plans: target 0.
- AI check: share of proposals that pass verification (diagnostic, not a goal).

## 8. Risks and open questions
- **Flat cost assumption** can overstate results at scale. Mitigated by scaling warnings; fixed properly by response curves (F13).
- **Small samples** can mislead. Mitigated by thin-data and interval warnings.
- **Garbage in:** the tool trusts the CSV. Validation catches format errors, not wrong numbers.
- Open: which guardrail types matter most to real users? Is a single shared cap per group enough, or are nested caps needed?

## 9. Roadmap
1. Rerun and compare plans (F10), saved CSV mappings for common export formats.
2. Auth and multi-user (F11), then connectors (F12).
3. Response curves and incrementality inputs (F13), scheduled re-runs when pending data settles.
