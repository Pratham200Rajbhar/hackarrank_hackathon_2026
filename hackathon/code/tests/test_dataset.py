"""Full offline run with independent checks and negative controls."""

import csv
import json
from collections import Counter
from pathlib import Path

from agent.data import DS
from evaluation.main import Raw, evaluate_case, gold_regression
from main import run


def test_worked_examples(tmp_path):
    results = gold_regression(tmp_path)
    assert len(results) == 37
    for row in results:
        assert all(row[k] for k in ("alloc", "unalloc", "metrics", "comps", "creative")), row
        assert row["ev_recall"] >= 0.99, row


def test_scored_data(tmp_path):
    requests = Path(DS) / "marketing_requests.csv"
    traces = tmp_path / "traces.jsonl"
    output = tmp_path / "output.csv"
    run(requests, output, str(traces))
    with requests.open() as f, output.open() as g:
        questions = list(csv.DictReader(f))
        rows = list(csv.DictReader(g))
    assert len({q["case_id"] for q in questions}) == len(questions) == 500
    raw = Raw()
    modes = Counter()
    for q, row, line in zip(questions, rows, traces.read_text().splitlines(), strict=True):
        trace = json.loads(line)
        modes[trace["mode"]] += 1
        assert q["case_id"] == row["case_id"] == trace["case_id"]
        verdict = evaluate_case(raw, q, row, trace)
        assert not verdict.fails, (q["case_id"], verdict.fails)
        corrupted = dict(row, unallocated_budget_usd=float(row["unallocated_budget_usd"]) + 1)
        assert evaluate_case(raw, q, corrupted, trace).fails
    assert set(modes) == {"rank", "options", "block"}
