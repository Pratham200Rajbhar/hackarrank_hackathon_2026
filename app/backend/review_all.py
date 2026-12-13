"""Batch-run the Gemini review agent over cases (rate-limited, cached in data/reviews.json)."""
import json, os, sys, csv
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "..", "code"))
from agent.data import Store, find_dataset
from agent.plan import Planner
from agent.agentic import analyze, llm_review

P = os.path.join(HERE, "data", "reviews.json")


def review_case(case_id, st=None, pl=None, reqs=None):
    if reqs is None:
        csv.field_size_limit(10**9)
        reqs = {r["case_id"]: r for r in csv.DictReader(open(os.path.join(find_dataset(), "marketing_requests.csv"), encoding="utf-8"))}
    st = st or Store(); pl = pl or Planner(st)
    plan = pl.plan(reqs[case_id]); flags, _ = analyze(plan)
    return llm_review(plan, flags)


if __name__ == "__main__":
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else 10**9
    csv.field_size_limit(10**9)
    reqs = {r["case_id"]: r for r in csv.DictReader(open(os.path.join(find_dataset(), "marketing_requests.csv"), encoding="utf-8"))}
    done = json.load(open(P)) if os.path.exists(P) else {}
    st = Store(); pl = Planner(st); n = 0
    for cid in reqs:
        if cid in done or n >= limit: continue
        try: done[cid] = review_case(cid, st, pl, reqs)
        except Exception as e: print(cid, "error", e); continue
        n += 1; json.dump(done, open(P, "w")); print(cid, done[cid]["verdict"], flush=True)
