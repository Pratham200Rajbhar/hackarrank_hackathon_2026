import pytest
from app.main import app
from fastapi.testclient import TestClient


@pytest.fixture(autouse=True)
def isolated_settings(tmp_path, monkeypatch):
    monkeypatch.setenv("BUDGETAGENT_DB", str(tmp_path / "test.db"))
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)


c = TestClient(app)
S = {"budget": 2000, "guardrail_pct": 5}


def test_full_flow(monkeypatch):
    mock_ai(monkeypatch)
    csv_text = c.get("/api/sample.csv").text
    assert c.post("/api/validate", json={"csv": csv_text}).json()["errors"] == []
    r = c.post("/api/analyses", json={"use_gemini": True, "title": "t", "csv": csv_text, "settings": S})
    assert r.status_code == 200
    a = r.json()
    assert a["plan"]["allocations"] and a["plan"]["unallocated"] == 400
    assert len(c.get("/api/analyses").json()) == 1
    assert c.post(f"/api/analyses/{a['id']}/decision", json={}).status_code == 404
    assert "decision" not in c.get(f"/api/analyses/{a['id']}").json()
    assert "decision" not in c.get("/api/analyses").json()[0]
    export = c.get(f"/api/analyses/{a['id']}/plan.csv")
    assert "UNALLOCATED" in export.text
    for response in (export, c.get("/api/template.csv")):
        assert response.headers["content-disposition"].startswith("attachment;")
        assert response.headers["content-type"].startswith("text/csv")
    assert a["plan"]["ai"]["strategy"] == "objective"
    assert (
        c.delete(f"/api/analyses/{a['id']}").status_code == 200
        and c.get(f"/api/analyses/{a['id']}").status_code == 404
    )


@pytest.mark.parametrize("gemini", [False, True])
def test_funding_group_and_safety_limit_apply_together(monkeypatch, gemini):
    mock_ai(monkeypatch)
    body = dict(
        csv="name,group,spend,outcomes,guardrail_bad,guardrail_total,max_spend\n"
        "Comet,West,200,40,2,100,650\nKite,East,100,50,1,100,950\nOrbit,West,200,80,9,100,500",
        settings=S | {"funding_group": "West"},
        use_gemini=gemini,
    )
    response = c.post("/api/analyses", json=body)
    assert response.status_code == 200
    plan = response.json()["plan"]
    assert [(x["name"], x["amount"]) for x in plan["allocations"]] == [("Comet", 650)]
    assert "outside the selected group" in plan["excluded"][0]["reason"]
    assert plan["unallocated"] == 1350
    body["settings"]["funding_group"] = "Unknown"
    assert c.post("/api/analyses", json=body).status_code == 422


def test_bad_input_gives_422_with_messages():
    r = c.post("/api/analyses", json={"csv": "name,spend\nx,1\n", "settings": S})
    assert r.status_code == 422
    r = c.post("/api/analyses", json={"csv": c.get("/api/sample.csv").text, "settings": {"budget": 0}})
    assert r.status_code == 422


def mock_ai(monkeypatch, checks=None):
    from campaign_ai import Gemini, Verdict

    monkeypatch.setenv("GEMINI_API_KEY", "offline-test")

    def answer(self, schema, task, data, media=()):
        if schema is Verdict:
            return Verdict(accepted=True, feedback="verified")
        return schema(
            strategy="objective",
            sources=["row_1"],
            checks=checks or [],
            explanation="Selected compliant placements",
            next_test="Compare openings",
        )

    monkeypatch.setattr(Gemini, "ask", answer)


def test_missing_key():
    assert (
        c.post(
            "/api/analyses", json={"use_gemini": True, "csv": c.get("/api/sample.csv").text, "settings": S}
        ).status_code
        == 503
    )


def test_brief_changes_funding(monkeypatch):
    brief = "Only UK placements are approved."
    mock_ai(
        monkeypatch,
        [
            dict(placement=f"row_{i}", requirement=brief, observation="Outside UK", status="fails")
            for i in (1, 2, 4)
        ]
        + [dict(placement="row_3", requirement=brief, observation="UK", status="meets")],
    )
    a = c.post(
        "/api/analyses",
        json={"use_gemini": True, "csv": c.get("/api/sample.csv").text, "settings": S, "brief": brief},
    ).json()
    assert a["plan"]["totals"]["spent"] == 600
    assert a["plan"]["ai"]["baseline"]["spent"] == 1600
    assert {r["group"] for r in a["plan"]["allocations"]} == {"UK"}
    c.delete("/api/analyses/" + a["id"])


def test_unverified_constraint_blocked(monkeypatch):
    mock_ai(
        monkeypatch, [dict(placement="row_1", requirement="invented", observation="missing", status="fails")]
    )
    assert (
        c.post(
            "/api/analyses", json={"use_gemini": True, "csv": c.get("/api/sample.csv").text, "settings": S}
        ).status_code
        == 502
    )


def test_local_default(monkeypatch):
    monkeypatch.setenv("GEMINI_API_KEY", "unused")
    from app.services import agent

    monkeypatch.setattr(agent, "plan_campaign", lambda *args: 1 / 0)
    body = dict(csv=c.get("/api/sample.csv").text, settings=S)
    result = c.post("/api/analyses", json=body).json()
    assert result["plan"]["mode"] == "local"
    assert c.post("/api/analyses", json=dict(body, brief="test")).status_code == 422
    c.delete("/api/analyses/" + result["id"])


@pytest.mark.parametrize(
    "data",
    [
        "name,spend,outcomes\nPromo,NaN,1",
        "name,spend,outcomes\nPromo,1,Infinity",
        "name,spend,outcomes\nPromo,10,1e999",
        "name,spend,outcomes\nPromo,1,2,extra",
        "name,spend,outcomes,spend\nPromo,1,2,3",
        "name,spend,outcomes,eligible\nPromo,1,2,maybe",
        "name,spend,outcomes,max_spend\nPromo,1,2,1.006",
        "name,spend,outcomes,group_cap\nPromo,1,2,-1",
        "name,spend,outcomes,guardrail_bad,guardrail_total\nPromo,1,2,22,10",
        'name,spend,outcomes\n"unterminated,50,5',
        "name,spend,outcomes\n",
    ],
)
def test_malformed_csv(data):
    assert c.post("/api/validate", json={"csv": data}).json()["errors"]
    assert c.post("/api/analyses", json={"csv": data, "settings": S}).status_code == 422


@pytest.mark.parametrize(
    "overrides",
    [
        {"budget": 0.006},
        {"guardrail_pct": 101},
        {"guardrail_pct": -1},
        {"budget": "NaN"},
        {"min_sample": -1},
        {"budget": "Infinity"},
    ],
)
def test_reject_invalid_settings(overrides):
    body = dict(csv=c.get("/api/sample.csv").text, settings=S | overrides)
    assert c.post("/api/analyses", json=body).status_code == 422


def test_retail_campaign():
    data = (
        "\ufeffname,group,spend,outcomes,guardrail_bad,guardrail_total,max_spend,group_cap,eligible\r\n"
        '"Search, local",North,"$1,250",250,5,100,275.50,350,yes\r\n'
        "Display,North,700,100,1,100,200,350,yes\r\n"
        "Retarget,South,100,50,,,200,,yes\r\n"
        "Seasonal,South,400,50,0,100,100,,no\r\n"
    )
    r = c.post("/api/analyses", json=dict(csv=data, settings=S | {"budget": 500}))
    assert r.status_code == 200
    a = r.json()
    path = "/api/analyses/" + a["id"]
    try:
        assert [x["amount"] for x in a["plan"]["allocations"]] == [275.5, 74.5]
        assert a["plan"]["unallocated"] == 150
        assert '"Search, local"' in c.get(path + "/plan.csv").text
    finally:
        c.delete(path)


def test_legacy_database_preserves_existing_reviews():
    import os
    import sqlite3
    from contextlib import closing

    with closing(sqlite3.connect(os.environ["BUDGETAGENT_DB"])) as db:
        db.execute(
            "CREATE TABLE analyses(id text primary key, created real, title text, csv text, settings text, plan text, review text, decision text)"
        )
        db.execute(
            """INSERT INTO analyses VALUES ('existing',0,'legacy','','{}','{}','{"saved":true}',null)"""
        )
        db.commit()
        response = c.post("/api/analyses", json={"csv": c.get("/api/sample.csv").text, "settings": S})
        assert response.status_code == 200
        assert c.get("/api/analyses/existing").json()["title"] == "legacy"
        assert db.execute("SELECT review FROM analyses WHERE id='existing'").fetchone()[0] == '{"saved":true}'


@pytest.mark.parametrize("visual_status,expected", [("meets", 650), ("fails", 0), ("uncertain", 0)])
def test_image_scoped_to_one_placement(monkeypatch, visual_status, expected):
    from app.services.agent import VisualCheck
    from campaign_ai import Gemini, Verdict, response_schema

    monkeypatch.setenv("GEMINI_API_KEY", "offline")
    brief = "Only West placements are approved."

    def answer(self, schema, task, data, media=()):
        if schema is VisualCheck:
            assert data["placement"] == "Comet" and len(media) == 1
            return schema(observation="Visual check", status=visual_status)
        assert not media
        if schema is Verdict:
            return schema(accepted=True, feedback="verified")
        allowed = response_schema(schema, data)["$defs"]["Check"]["properties"]["placement"]["enum"]
        assert "row_3" not in allowed and ("row_2" in allowed) == (expected > 0)
        assert data["evidence"]["blocked"]["row_3"]["guardrail_rate_pct"] == 9
        return schema(
            strategy="objective",
            checks=[dict(placement="row_1", requirement=brief, observation="East", status="fails")]
            + (
                [dict(placement="row_2", requirement=brief, observation="West", status="meets")]
                if expected
                else []
            ),
            explanation="West only",
            next_test="Check alternate copy",
            sources=["row_2"],
        )

    monkeypatch.setattr(Gemini, "ask", answer)
    body = dict(
        csv="name,group,spend,outcomes,guardrail_bad,guardrail_total,max_spend\nKite,East,100,50,1,100,950\nComet,West,200,40,2,100,650\nOrbit,West,200,80,9,100,500",
        brief=brief,
        creative="data:image/png;base64,iVBORw0KGgo=",
        creative_row="row_2",
        use_gemini=True,
        settings=S,
    )
    plan = c.post("/api/analyses", json=body).json()["plan"]
    assert plan["totals"]["spent"] == expected
    assert plan["ai"]["image_check"]["placement"] == "row_2"
    assert c.post("/api/analyses", json=dict(body, creative_row="row_4")).status_code == 422


def test_missing_placement_fails_closed(monkeypatch):
    mock_ai(monkeypatch)
    body = dict(use_gemini=True, brief="Only UK placements.", settings=S, csv=c.get("/api/sample.csv").text)
    assert c.post("/api/analyses", json=body).status_code == 502
    assert c.get("/api/analyses").json() == []
