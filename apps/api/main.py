"""HTTP API. Stores each analysis (your CSV, settings, plan, review, decision) in a local SQLite file."""
from __future__ import annotations
import csv, io, json, os, sqlite3, sys, time, uuid
from decimal import Decimal, InvalidOperation
from typing import Optional
from fastapi import FastAPI, HTTPException
from fastapi.responses import PlainTextResponse
from pydantic import BaseModel

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "packages", "core"))
from budgetagent import Settings, make_plan, parse_placements_csv, SAMPLE_CSV, TEMPLATE_CSV
from budgetagent import agent, llm

DB = os.environ.get("BUDGETAGENT_DB", os.path.join(os.path.expanduser("~"), ".budgetagent", "data.db"))
app = FastAPI(title="Budget Agent")


def db():
    os.makedirs(os.path.dirname(DB), exist_ok=True)
    c = sqlite3.connect(DB); c.row_factory = sqlite3.Row
    c.execute("create table if not exists analyses(id text primary key, created real, title text, csv text, settings text, plan text, review text, decision text)")
    return c


class SettingsIn(BaseModel):
    budget: float
    objective: str = "cost_per_outcome"
    guardrail_op: str = "<="
    guardrail_pct: Optional[float] = None
    guardrail_name: str = "guardrail rate"
    outcome_value: Optional[float] = None
    incentive_cost: float = 0
    min_sample: int = 30


class AnalysisIn(BaseModel):
    title: str = "Untitled analysis"
    csv: str
    settings: SettingsIn


class DecisionIn(BaseModel):
    status: str
    note: str = ""


def D(x): return None if x is None else Decimal(str(x))


def to_settings(s: SettingsIn) -> Settings:
    return Settings(budget=D(s.budget), objective=s.objective, guardrail_op=s.guardrail_op, guardrail_pct=D(s.guardrail_pct),
                    guardrail_name=s.guardrail_name.strip() or "guardrail rate", outcome_value=D(s.outcome_value),
                    incentive_cost=D(s.incentive_cost), min_sample=s.min_sample)


def compute(csv_text: str, s: SettingsIn):
    ps, errs = parse_placements_csv(csv_text)
    if errs: raise HTTPException(422, {"errors": errs})
    try: return ps, make_plan(ps, to_settings(s))
    except ValueError as e: raise HTTPException(422, {"errors": str(e).split("; ")})
    except InvalidOperation: raise HTTPException(422, {"errors": ["a number could not be read"]})


def row_out(r, full=False):
    d = {"id": r["id"], "created": r["created"], "title": r["title"], "plan": json.loads(r["plan"]),
         "decision": json.loads(r["decision"]) if r["decision"] else None,
         "reviewed": r["review"] is not None}
    if full:
        d.update(csv=r["csv"], settings=json.loads(r["settings"]), review=json.loads(r["review"]) if r["review"] else None)
    return d


def get_row(c, aid):
    r = c.execute("select * from analyses where id=?", (aid,)).fetchone()
    if not r: raise HTTPException(404, "analysis not found")
    return r


@app.get("/api/health")
def health(): return {"ok": True, "llm": llm.available(), "model": llm.model()}


@app.get("/api/sample.csv", response_class=PlainTextResponse)
def sample(): return SAMPLE_CSV


@app.get("/api/template.csv", response_class=PlainTextResponse)
def template(): return TEMPLATE_CSV


@app.post("/api/validate")
def validate(body: dict):
    ps, errs = parse_placements_csv(body.get("csv", ""))
    return {"rows": [{"name": p.name, "group": p.group, "spend": float(p.spend), "outcomes": p.outcomes, "guardrail_bad": p.guardrail_bad,
                      "guardrail_total": p.guardrail_total, "max_spend": None if p.max_spend is None else float(p.max_spend),
                      "group_cap": None if p.group_cap is None else float(p.group_cap), "eligible": p.eligible} for p in ps], "errors": errs}


@app.post("/api/analyses")
def create(a: AnalysisIn):
    _, plan = compute(a.csv, a.settings)
    aid = uuid.uuid4().hex[:10]
    with db() as c:
        c.execute("insert into analyses values(?,?,?,?,?,?,?,?)", (aid, time.time(), a.title.strip() or "Untitled analysis", a.csv,
                                                                    a.settings.model_dump_json(), json.dumps(plan.to_dict()), None, None))
        return row_out(get_row(c, aid), True)


@app.get("/api/analyses")
def list_all():
    with db() as c: return [row_out(r) for r in c.execute("select * from analyses order by created desc")]


@app.get("/api/analyses/{aid}")
def get_one(aid: str):
    with db() as c: return row_out(get_row(c, aid), True)


@app.delete("/api/analyses/{aid}")
def delete(aid: str):
    with db() as c: get_row(c, aid); c.execute("delete from analyses where id=?", (aid,))
    return {"deleted": aid}


@app.post("/api/analyses/{aid}/review")
def review(aid: str):
    if not llm.available(): raise HTTPException(503, "Set GEMINI_API_KEY on the server to enable the AI check.")
    with db() as c:
        r = get_row(c, aid); s = SettingsIn(**json.loads(r["settings"]))
        ps, plan = compute(r["csv"], s)
        try: rv = agent.review(ps, to_settings(s), plan)
        except Exception as e: raise HTTPException(502, f"AI check failed: {e}")
        c.execute("update analyses set review=? where id=?", (json.dumps(rv), aid))
    return rv


@app.post("/api/analyses/{aid}/decision")
def decide(aid: str, d: DecisionIn):
    if d.status not in ("approved", "rejected"): raise HTTPException(422, "status must be approved or rejected")
    v = {"status": d.status, "note": d.note, "at": time.time()}
    with db() as c: get_row(c, aid); c.execute("update analyses set decision=? where id=?", (json.dumps(v), aid))
    return v


@app.get("/api/analyses/{aid}/plan.csv", response_class=PlainTextResponse)
def plan_csv(aid: str):
    with db() as c: p = json.loads(get_row(c, aid)["plan"])
    b = io.StringIO(); w = csv.writer(b, lineterminator="\n")
    w.writerow(["name", "group", "amount", "cost_per_outcome", "expected_outcomes", "guardrail_rate_pct"])
    for a in p["allocations"]: w.writerow([a["name"], a["group"], a["amount"], a["cost_per_outcome"], a["expected_outcomes"], a["guardrail_rate_pct"]])
    w.writerow(["UNALLOCATED", "", p["unallocated"], "", "", ""])
    return b.getvalue()
