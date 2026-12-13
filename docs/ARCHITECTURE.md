# Architecture

## Overview
```
 Browser ── Next.js (frontend, :3000) ── /api/* rewrite ──▶ FastAPI (backend, :8000) ──▶ SQLite file
                                                               │
                                                               └──▶ Gemini (optional, outbound HTTPS)
```
Two deployable parts: a stateless-looking Next.js UI and a FastAPI service that owns all logic and storage.

## Repository layout
```
backend/
  app/
    main.py            creates the FastAPI app, mounts the router
    api/               router.py, routes/health.py, routes/analyses.py   (HTTP only: parse, call services, shape responses)
    schemas/           Pydantic request models                           (input validation)
    domain/models.py   dataclasses: Placement, Settings, Plan            (no framework imports)
    services/          business logic
      csv_import.py      CSV -> Placements, row-level errors
      allocator.py       exclusion rules, ranking, caps, fill, totals
      analyzer.py        risk flags and confidence
      agent.py           LLM proposal + hard-rule verifier + summary check
      llm.py             Gemini client (stdlib urllib, throttled, retries)
      planning.py        request schema -> domain, maps errors to HTTP 422
    db/                session.py (connection, table), repository.py (all SQL)
    core/config.py     settings and environment
  tests/               unit tests (services) and API tests
frontend/app/          pages: / (list), /new (form), /analyses/[id] (result)
docs/                  PRD, architecture, design notes, screenshots
hackathon/             separate HackerRank entry; not part of the product
```
Dependency direction: `api → services → domain`; `api → db`; services never import `api` or `db`.

## Request flow: create an analysis
1. `POST /api/analyses {title, csv, settings}` hits `routes/analyses.py`; Pydantic validates the body.
2. `planning.compute` calls `csv_import.parse_placements_csv`. Bad rows return `422 {errors:[...]}`.
3. `allocator.make_plan` validates settings, then:
   1. Excludes rows that are not eligible, not reported, have no outcomes, have an unsettled or failing safety rate, or lose money (net-value goal).
   2. Ranks the rest: cost per outcome ascending (ties: more outcomes, then name), or net return per dollar descending.
   3. Fills the budget in rank order, limited by the row cap and the remaining shared group cap; amounts are rounded to cents.
   4. Computes totals (spent, expected outcomes, blended cost, net value).
4. `analyzer.analyze` adds risk flags and a confidence level (distinct warning kinds: 0 → high, 1–2 → medium, 3+ or nothing funded → low).
5. `repository.insert` stores the CSV, settings and plan as JSON in SQLite and returns the saved record.

## AI check flow
`POST /api/analyses/{id}/review` → rebuilds the plan from the stored CSV → `agent.review`:
1. Sends the model a compact table (budget, objective, limit, each row with `fundable` and the reason if not).
2. Parses the model's JSON split.
3. `verify()` re-checks every hard rule: known row, no duplicates, fundable, row cap, group cap, total within budget.
4. Scores the proposal with the same objective as the engine and returns a verdict: `matches_engine`, `better_than_engine`, `worse_than_engine` or `rejected`.
5. Checks that every number in the summary appears in the data (or is the proposal's own total); others are returned as `unsupported_numbers`.

The stored plan is never overwritten by the model. Without `GEMINI_API_KEY` the endpoint returns 503 and the UI hides the button's function.

## Data model
One table, `analyses(id, created, title, csv, settings, plan, review, decision)`. `settings`, `plan`, `review` and `decision` are JSON. The CSV is kept so a plan can be reproduced exactly. Path: `BUDGETAGENT_DB` or `~/.budgetagent/data.db`.

## API
| Method | Path | Purpose |
|---|---|---|
| GET | `/api/health` | liveness, whether the LLM is configured |
| GET | `/api/sample.csv`, `/api/template.csv` | download example and empty template |
| POST | `/api/validate` | parse CSV, return rows and errors |
| POST | `/api/analyses` | build and save a plan |
| GET | `/api/analyses`, `/api/analyses/{id}` | list, fetch |
| DELETE | `/api/analyses/{id}` | delete |
| POST | `/api/analyses/{id}/review` | run the AI check |
| POST | `/api/analyses/{id}/decision` | approve or reject with a note |
| GET | `/api/analyses/{id}/plan.csv` | download plan |

## Key design decisions
| Decision | Reason |
|---|---|
| Deterministic engine owns all money decisions | Auditable, reproducible, no hallucinated amounts |
| LLM only proposes; code verifies; never overrides | Gives a useful second opinion without trusting it |
| `Fraction` for limit checks, `Decimal` for money | A value exactly at the limit must pass; no float drift |
| Unsettled or missing safety data excludes a row | "Unknown" is not "safe" |
| Wilson interval for safety rates | Flags plans that only pass because the sample is small |
| SQLite, no auth in v0.1 | Zero-setup local use; auth is on the roadmap |
| Gemini via OpenAI-compatible endpoint with stdlib `urllib` | No SDK dependency; provider is swappable via `GEMINI_URL` |
| Plain CSS in Next.js, proxy via rewrites | Small surface, no CORS configuration |

## Configuration
| Variable | Default | Meaning |
|---|---|---|
| `BUDGETAGENT_DB` | `~/.budgetagent/data.db` | SQLite path |
| `GEMINI_API_KEY` | unset | enables the AI check |
| `GEMINI_MODEL` | `gemini-3.5-flash-lite` | model name |
| `GEMINI_RPM` | `12` | client-side rate limit (free tier is 15/min) |
| `API_URL` (frontend) | `http://127.0.0.1:8000` | where Next.js proxies `/api` |

## Testing and CI
- `backend/tests/test_core.py`: ranking, caps, group caps, exact limit boundary, unsettled/pending rows, net value, flags, validation, CSV errors, verifier rejections.
- `backend/tests/test_api.py`: full create → decide → export → delete flow, 422 paths, 503 without key.
- GitHub Actions runs the backend tests and a frontend production build on every push.

## Known limits and next steps
- Flat cost per outcome up to the cap; no response curves.
- SQLite and no auth limit it to single-user or trusted-network use. For multi-user: add auth, move to Postgres, key rows by user.
- The Gemini client runs inside the request, which can take seconds; move to a background job if usage grows.
