# Budget Agent

Upload your own campaign results, set a budget and a safety limit, and get a budget plan you can check line by line. Choose a local CSV baseline or use Gemini to interpret a client brief and select the funding strategy. Python calculates the amounts and checks the limits.

## What it does
- **Plan**: funds the cheapest proven outcomes first, respecting per-placement caps, caps shared by a market or channel, and eligibility.
- **Guardrail**: a placement is funded only if its safety rate (refunds, uninstalls, late orders...) is settled and within your limit. Unsettled data is never assumed good.
- **Risks in plain words**: thin data, scaling far beyond the spend your history came from, safety rates that are statistically uncertain (Wilson interval), ties, cheaper options held back by unsettled data.
- **Campaign strategy** — Gemini checks brief restrictions and an optional JPG or PNG against placements. It can exclude placements or choose historical spend caps or minimum sample sizes. A second model call reviews the simulation before saving. A rejected AI plan never silently falls back to local results.
- **Results** — Download the plan or adjust settings and save another analysis.

## Quick start
Use Python 3.12, Node.js 22, npm, Make and Bash 4.3+. From the repository root, run these in one terminal.

```bash
make setup   # create .env files, install dependencies, test and build
make run     # start the API and Next.js development server
```

Press Ctrl+C to stop both servers. On subsequent starts, just run `make run`.
The API listens on http://localhost:8000.

Setup preserves existing `backend/.env` and `frontend/.env` files. For Gemini planning, set `GEMINI_API_KEY` in `backend/.env` and restart the servers. Keep credentials out of the frontend.

Open http://localhost:3000, click **New analysis**, then **Load sample** to try it, or upload your own CSV.

Campaign data stays local by default. Selecting Gemini under **Campaign strategy** authorizes sending that analysis to Google, including parsed placement data, settings, brief and image. For an image, select its placement and describe the required visual in the brief. A failed or uncertain image check excludes that placement. The server stores the CSV, brief and final strategy in SQLite. It does not store the original image. Check the model’s interpretation before spending.

The challenge runner uses the same Gemini implementation in `hackathon/code/campaign_ai.py`. See the [challenge guide](hackathon/code/README.md) for its separate batch workflow and FFmpeg requirement.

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
hackathon/        HackerRank Orchestrate Dec 2026 entry: rules, problem statement, dataset, code/ (solution) (separate from the product)
docs/             design notes
```

## Honest limits
- It assumes **constant cost per outcome up to each cap**. Real costs rise with scale; the tool warns but does not model response curves.
- Point estimates plus a guardrail interval, not a full statistical or incrementality model.
- It allocates over the history you give it; it does not connect to ad platforms yet.
- No login: run it locally or behind your own access control.

Environment: `GEMINI_API_KEY`, `GEMINI_MODEL` (default `gemini-3.5-flash-lite`), `GEMINI_RPM`, `LLM_MAX_COST_USD` (estimated threshold per analysis or batch), `BUDGETAGENT_DB`.
