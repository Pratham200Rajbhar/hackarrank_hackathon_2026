# HackerRank Orchestrate (December 2026): "Are the Campaigns Working?"

Kept separate from the product in `backend/` and `frontend/`.

- `problem_statement.md`, `AGENTS.md`, `SUBMISSION.md`, `agent_trace_instructions.md`, `UPSTREAM_README.md`: official files, copied unchanged from
  https://github.com/interviewstreet/hackerrank-orchestrate-december26 (commit `44cc3a7`).
- `dataset/`: official dataset (SQLite tables, briefs, media, 500 requests, 37 sample plans), unchanged.
- `code/`: local benchmark, Gemini campaign planner and independent evaluator. See `code/README.md`.

```bash
cd hackathon/code
python3 main.py                      # offline baseline writes ../output.csv (not tracked), traces, usage report
python3 evaluation/main.py           # writes evaluation/evaluation.md
python3 -m pytest -q tests           # 37 sample plans must match
```
Submission files (`output.csv`, `code.zip`, `chat_transcript.zip`, `log.txt`) are deliberately not committed, per `AGENTS.md`.
