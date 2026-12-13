import csv
import json
import shutil
from pathlib import Path

import pytest
from agent.data import DS, Store
from agent.plan import Planner
from agent.strategy import recommend
from campaign_ai import Inspection, Recommendation, Verdict


class Fixture:
    model = "mock"

    def __init__(self):
        self.calls = []
        self.rounds = 0

    def ask(self, schema, task, data, media=()):
        self.calls.append(schema.__name__)
        if schema is Inspection:
            return Inspection(inspect=[], requirements=["training caption"])
        labels = [part for part in media if isinstance(part, str)]
        assert len(labels) == 6
        assert any("ad_200@scope_1094" in x and "[400," in x for x in labels)
        assert any("ad_201@scope_1094" in x and "[31700," in x for x in labels)
        if schema is Verdict:
            return Verdict(accepted=True, feedback="Confirmed")
        self.rounds += 1
        items = data["evidence"]["placements"]
        return Recommendation(
            strategy="objective",
            explanation="Training caption required",
            next_test="Test headline length",
            sources=["ad-limit_819"] if self.rounds > 1 else ["unknown"],
            checks=[
                dict(
                    placement=k,
                    requirement="training caption",
                    observation="Has caption" if "ad_200" in k else "Missing caption",
                    status="meets" if "ad_200" in k else "fails",
                )
                for k in items
            ],
        )


@pytest.mark.skipif(not shutil.which("ffmpeg"), reason="requires FFmpeg")
def test_delivered_window_and_repair():
    with open(Path(DS) / "marketing_requests.csv") as f:
        req = next(r for r in csv.DictReader(f) if r["case_id"] == "case_71")
    planner = Planner(Store())
    base = planner.plan(req)
    assert base["alloc"][0][0].ad_id == "ad_201"
    model = Fixture()
    plan, row, report = recommend(model, planner, base)
    assert model.rounds == 2
    assert [(p.ad_id, v) for p, v in plan["alloc"]] == [("ad_200", 150)]
    assert len(report["inspected"]) == 2
    assert "video-segment_555" in {x["source_id"] for x in json.loads(row["evidence_refs_json"])}
