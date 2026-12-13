# Budget Agent

Upload your own campaign results, set a budget and a safety limit, and get a budget plan you can check line by line. Rules and money are handled by deterministic code; an optional Gemini check reviews the plan but can never override it.

## What it does
- **Plan**: funds the cheapest proven outcomes first, respecting per-placement caps, caps shared by a market or channel, and eligibility.
- **Guardrail**: a placement is funded only if its safety rate (refunds, uninstalls, late orders...) is settled and within your limit. Unsettled data is never assumed good.
- **Risks in plain words**: thin data, scaling far beyond the spend your history came from, safety rates that are statistically uncertain (Wilson interval), ties, cheaper options held back by unsettled data.
- **AI check (optional)**: Gemini proposes its own split; code re-verifies every rule. Summary numbers not found in your data are flagged.
- **Human decision**: approve or reject with a note. Download the plan as CSV.

## Quick start
```bash
make install
GEMINI_API_KEY=... make backend    # optional key; API on http://localhost:8000
make frontend                      # UI on http://localhost:3000
make test
```
Open http://localhost:3000, click **New analysis**, then **Load sample** to try it, or upload your own CSV.

## Your CSV
`name,group,spend,outcomes,guardrail_bad,guardrail_total,max_spend,group_cap,eligible` (blank = unknown or no cap). Template: `/api/template.csv`.

## Layout
```
backend/
  app/
    main.py         creates the FastAPI app
    api/            router.py and routes/ (health, analyses)
    core/           config (settings, env vars)
    db/             session.py (SQLite connection), repository.py (all SQL)
    schemas/        Pydantic request models
    domain/         plain dataclasses (Placement, Settings, Plan)
    services/       allocator, analyzer, csv_import, planning, agent, llm (the business logic)
  tests/            unit tests for services + API tests
  requirements.txt
frontend/         Next.js UI (plain CSS), proxies /api to the backend
examples/         sample CSV
hackathon/        HackerRank Orchestrate Dec 2026 entry: rules, problem statement, dataset, solution (separate from the product)
docs/             design notes
```

## Honest limits
- It assumes **constant cost per outcome up to each cap**. Real costs rise with scale; the tool warns but does not model response curves.
- Point estimates plus a guardrail interval, not a full statistical or incrementality model.
- It allocates over the history you give it; it does not connect to ad platforms yet.
- No login: run it locally or behind your own access control.

Environment: `GEMINI_API_KEY`, `GEMINI_MODEL` (default `gemini-3.5-flash-lite`), `GEMINI_RPM`, `BUDGETAGENT_DB`.
