#!/usr/bin/env python3
"""Run the campaign agent over marketing_requests.csv and write output.csv at the repo root."""

import argparse
import csv
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from agent.assemble import build_row
from agent.data import DS, ROOT, Store
from agent.plan import Planner
from agent.usage import Usage

COLS = [
    "case_id",
    "allocations_json",
    "unallocated_budget_usd",
    "decision_metrics_json",
    "creative_recommendations_json",
    "comparisons_json",
    "evidence_refs_json",
    "rationale",
]


def run(requests_csv, out_csv, trace_path=None, usage_path=None, *, use_ai=False, cache_dir=None):
    csv.field_size_limit(10**9)
    t0 = time.time()
    usage = Usage()
    st = Store()
    pl = Planner(st)
    if use_ai:
        from agent.strategy import recommend
        from campaign_ai import Gemini

        ai = Gemini(usage, cache_dir)
    reqs = list(csv.DictReader(open(requests_csv, encoding="utf-8")))
    rows, traces = [], []
    for r in reqs:
        st.calls.clear()
        plan = pl.plan(r)
        report = None
        if use_ai:
            plan, row, report = recommend(ai, pl, plan)
        else:
            row = build_row(plan, st)
        rows.append(row)
        traces.append(
            {
                "ai": report,
                "case_id": r["case_id"],
                "mode": plan["mode"],
                "scopes_read": sorted(plan["scopes"]),
                "placements_considered": len(plan["P"]),
                "funded": [(p.ad_id, p.scope_id, a) for p, a in plan["alloc"]],
                "unallocated": plan["left"],
                "tool_calls": [dict(c) for c in st.calls],
                "decisions": {
                    "approval": (plan.get("approval") or {}).get("approved"),
                    "shared_cap": plan.get("shared") and plan["shared"][1],
                    "options": plan["trace"].get("options_info")
                    and plan["trace"]["options_info"].get("chosen"),
                    "block": plan["trace"].get("block_info"),
                },
            }
        )
    with open(out_csv, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLS, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    if trace_path:
        os.makedirs(os.path.dirname(trace_path) or ".", exist_ok=True)
        with open(trace_path, "w", encoding="utf-8") as f:
            for t in traces:
                f.write(json.dumps(t, ensure_ascii=False) + "\n")
    if usage_path:
        usage.report(len(rows), time.time() - t0, usage_path)
    return rows


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--requests", default=os.path.join(DS, "marketing_requests.csv"))
    ap.add_argument("--out", default=os.path.join(ROOT, "output.csv"))
    ap.add_argument("--trace", default=os.path.join(HERE, "traces", "run_traces.jsonl"))
    ap.add_argument(
        "--gemini", action="store_true", help="Send evidence and sampled creatives to Google Gemini"
    )
    ap.add_argument("--cache-dir", help="Optional private directory for resuming development runs")
    ap.add_argument("--usage", default=os.path.join(HERE, "evaluation", "usage_report.md"))
    a = ap.parse_args()
    if a.gemini:
        from dotenv import load_dotenv

        load_dotenv(os.path.join(HERE, "..", "..", "backend", ".env"))
    rows = run(a.requests, a.out, a.trace, a.usage, use_ai=a.gemini, cache_dir=a.cache_dir)
    print(f"wrote {len(rows)} plans to {a.out}")
