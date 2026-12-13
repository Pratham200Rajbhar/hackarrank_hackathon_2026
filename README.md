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
GEMINI_API_KEY=...   make api      # optional key; http://localhost:8000
make web                            # http://localhost:3000
make test
```
Open http://localhost:3000, click **New analysis**, then **Load sample** to try it, or upload your own CSV.

## Your CSV
`name,group,spend,outcomes,guardrail_bad,guardrail_total,max_spend,group_cap,eligible` (blank = unknown or no cap). Template: `/api/template.csv`.

## Layout
```
packages/core      budgetagent: models, allocator, risk analysis, CSV import, Gemini agent (stdlib only) + tests
apps/api           FastAPI service, SQLite storage (BUDGETAGENT_DB, default ~/.budgetagent/data.db) + tests
apps/web           Next.js UI (plain CSS)
adapters/hackathon the HackerRank Orchestrate entry (dataset-specific engine, evaluator); see its README
examples, docs     sample data and notes
```

## Honest limits
- It assumes **constant cost per outcome up to each cap**. Real costs rise with scale; the tool warns but does not model response curves.
- Point estimates plus a guardrail interval, not a full statistical or incrementality model.
- It allocates over the history you give it; it does not connect to ad platforms yet.
- No login: run it locally or behind your own access control.

Environment: `GEMINI_API_KEY`, `GEMINI_MODEL` (default `gemini-3.5-flash-lite`), `GEMINI_RPM`, `BUDGETAGENT_DB`.
