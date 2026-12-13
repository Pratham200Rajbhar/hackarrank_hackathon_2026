"""Regression: the agent must reproduce the allocations of the 37 worked sample plans."""
import csv, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
import pytest
from main import run
from agent.data import find_dataset
try: DS = find_dataset()
except Exception: DS = None
pytestmark = pytest.mark.skipif(DS is None, reason="set ORCH_DATASET to the hackathon dataset folder")


def test_sample_allocations_match(tmp_path):
    out = str(tmp_path / "s.csv")
    run(os.path.join(DS, "sample_marketing_requests.csv"), out)
    csv.field_size_limit(10**9)
    M = {r["case_id"]: r for r in csv.DictReader(open(out, encoding="utf-8"))}
    G = {r["case_id"]: r for r in csv.DictReader(open(os.path.join(DS, "sample_output.csv"), encoding="utf-8"))}
    key = lambda r: sorted((x["ad_variant_id"], x["scope"]["scope_id"], round(x["allocation_usd"], 2)) for x in json.loads(r["allocations_json"]))
    for c, g in G.items():
        assert key(M[c]) == key(g), c
        assert float(M[c]["unallocated_budget_usd"]) == float(g["unallocated_budget_usd"]), c
