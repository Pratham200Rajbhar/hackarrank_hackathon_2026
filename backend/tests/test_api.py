import os, sys, tempfile
os.environ["BUDGETAGENT_DB"] = os.path.join(tempfile.mkdtemp(), "t.db")
os.environ.pop("GEMINI_API_KEY", None)
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from fastapi.testclient import TestClient
from app import main

c = TestClient(main.app)
S = {"budget": 2000, "guardrail_pct": 5}


def test_full_flow():
    csv_text = c.get("/api/sample.csv").text
    assert c.post("/api/validate", json={"csv": csv_text}).json()["errors"] == []
    r = c.post("/api/analyses", json={"title": "t", "csv": csv_text, "settings": S}); assert r.status_code == 200
    a = r.json(); assert a["plan"]["allocations"] and a["plan"]["unallocated"] == 400
    assert len(c.get("/api/analyses").json()) == 1
    assert c.post(f"/api/analyses/{a['id']}/decision", json={"status": "approved"}).status_code == 200
    assert c.get(f"/api/analyses/{a['id']}").json()["decision"]["status"] == "approved"
    assert "UNALLOCATED" in c.get(f"/api/analyses/{a['id']}/plan.csv").text
    assert c.post(f"/api/analyses/{a['id']}/review").status_code == 503   # no key configured
    assert c.delete(f"/api/analyses/{a['id']}").status_code == 200 and c.get(f"/api/analyses/{a['id']}").status_code == 404


def test_bad_input_gives_422_with_messages():
    r = c.post("/api/analyses", json={"csv": "name,spend\nx,1\n", "settings": S}); assert r.status_code == 422
    r = c.post("/api/analyses", json={"csv": c.get("/api/sample.csv").text, "settings": {"budget": 0}}); assert r.status_code == 422
    assert c.post("/api/analyses/nope/decision", json={"status": "approved"}).status_code == 404
