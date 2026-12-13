# Campaign Budget Agent: review app

Plain, small UI on top of the deterministic engine in `code/`, plus a Gemini review agent.

## How it works
1. **Engine** (`code/agent/*`): reads only evidence dated on or before the cutoff, applies caps, approvals and limits with exact arithmetic, and produces the plan.
2. **Risk analysis** (`code/agent/agentic.py: analyze`): flags small samples, near-limit results, ties, and cheaper options held back only by unsettled data. Gives a high/medium/low confidence.
3. **Review agent** (`llm_review`): Gemini proposes its own split from the same evidence table. Code re-checks every hard rule (budget, scope caps, eligibility, limit met). A proposal is only ever adopted if feasible and strictly better; the submitted `output.csv` always comes from the engine. Numbers in the agent's summary are checked against the evidence and flagged if unsupported.
4. **Human decision**: approve or reject each case with a note; export decisions as CSV.

## Run
```bash
pip install -r requirements.txt          # fastapi, uvicorn
python3 backend/build.py                 # run engine over all cases -> backend/data/cases.json
cd backend && uvicorn app:app --port 8000
cd ../web && npm install && npm run build && npm start   # http://localhost:3000
python3 backend/review_all.py [N]        # optional: batch agent review (rate-limited, cached)
```
Gemini: set `GEMINI_API_KEY` (or use a proxy that injects it). `GEMINI_MODEL` defaults to `gemini-3.5-flash-lite`; `GEMINI_RPM` defaults to 12 (free tier is 15/min).
Set `ORCH_DATASET` if the dataset folder is not found automatically.
