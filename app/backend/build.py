"""Run the engine over every request and store one JSON record per case for the API."""
import csv, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "..", "code"))
from agent.data import Store
from agent.plan import Planner
from agent.assemble import build_row
from agent.agentic import analyze, candidates

OUT = os.path.join(HERE, "data"); os.makedirs(OUT, exist_ok=True)


def build(requests_csv=None):
    from agent.data import find_dataset
    ds = find_dataset()
    csv.field_size_limit(10**9)
    reqs = list(csv.DictReader(open(requests_csv or os.path.join(ds, "marketing_requests.csv"), encoding="utf-8")))
    st = Store(); pl = Planner(st); cases = []
    for r in reqs:
        st.calls.clear(); plan = pl.plan(r); row = build_row(plan, st)
        flags, conf = analyze(plan)
        cases.append({"case_id": r["case_id"], "campaign_id": r["campaign_id"], "question": r["question"], "as_of": r["as_of"],
                      "budget_usd": float(r["budget_usd"]), "objective": r["objective"],
                      "secondary": f"{r['secondary_metric']} {r['secondary_operator']} {r['secondary_limit_pct']}%",
                      "mode": plan["mode"], "confidence": conf, "flags": flags,
                      "allocations": json.loads(row["allocations_json"]), "unallocated": float(row["unallocated_budget_usd"]),
                      "metrics": json.loads(row["decision_metrics_json"]), "creative": json.loads(row["creative_recommendations_json"]),
                      "comparisons": json.loads(row["comparisons_json"]), "evidence": json.loads(row["evidence_refs_json"]),
                      "rationale": row["rationale"], "candidates": candidates(plan),
                      "tool_calls": [dict(c) for c in st.calls]})
    json.dump(cases, open(os.path.join(OUT, "cases.json"), "w"))
    return cases


if __name__ == "__main__":
    c = build(); print(len(c), "cases built")
