import csv, io
from fastapi import APIRouter, HTTPException
from fastapi.responses import PlainTextResponse
from app.db import repository as repo
from app.schemas.analysis import AnalysisCreate, DecisionIn, SettingsIn, ValidateIn
from app.services import agent, llm
from app.services.csv_import import parse_placements_csv
from app.services.planning import compute, to_settings

router = APIRouter()


def _summary(a: dict) -> dict:
    return {"id": a["id"], "created": a["created"], "title": a["title"], "plan": a["plan"], "decision": a["decision"], "reviewed": a["review"] is not None}


def _or_404(aid: str) -> dict:
    a = repo.get(aid)
    if not a: raise HTTPException(404, "analysis not found")
    return a


@router.post("/validate")
def validate(body: ValidateIn):
    ps, errs = parse_placements_csv(body.csv)
    f = lambda v: None if v is None else float(v)
    return {"rows": [{"name": p.name, "group": p.group, "spend": float(p.spend), "outcomes": p.outcomes, "guardrail_bad": p.guardrail_bad,
                      "guardrail_total": p.guardrail_total, "max_spend": f(p.max_spend), "group_cap": f(p.group_cap), "eligible": p.eligible} for p in ps], "errors": errs}


@router.post("/analyses")
def create(body: AnalysisCreate):
    _, plan = compute(body.csv, body.settings)
    aid = repo.insert(body.title.strip() or "Untitled analysis", body.csv, body.settings.model_dump(), plan.to_dict())
    return repo.get(aid)


@router.get("/analyses")
def list_all(): return [_summary(a) for a in repo.list_all()]


@router.get("/analyses/{aid}")
def get_one(aid: str): return _or_404(aid)


@router.delete("/analyses/{aid}")
def delete(aid: str):
    _or_404(aid); repo.delete(aid); return {"deleted": aid}


@router.post("/analyses/{aid}/review")
def review(aid: str):
    if not llm.available(): raise HTTPException(503, "Set GEMINI_API_KEY on the server to enable the AI check.")
    a = _or_404(aid); s = SettingsIn(**a["settings"]); ps, plan = compute(a["csv"], s)
    try: rv = agent.review(ps, to_settings(s), plan)
    except Exception as e: raise HTTPException(502, f"AI check failed: {e}")
    repo.set_review(aid, rv); return rv


@router.post("/analyses/{aid}/decision")
def decide(aid: str, d: DecisionIn):
    if d.status not in ("approved", "rejected"): raise HTTPException(422, "status must be approved or rejected")
    _or_404(aid); return repo.set_decision(aid, d.status, d.note)


@router.get("/analyses/{aid}/plan.csv", response_class=PlainTextResponse)
def plan_csv(aid: str):
    p = _or_404(aid)["plan"]; b = io.StringIO(); w = csv.writer(b, lineterminator="\n")
    w.writerow(["name", "group", "amount", "cost_per_outcome", "expected_outcomes", "guardrail_rate_pct"])
    for x in p["allocations"]: w.writerow([x["name"], x["group"], x["amount"], x["cost_per_outcome"], x["expected_outcomes"], x["guardrail_rate_pct"]])
    w.writerow(["UNALLOCATED", "", p["unallocated"], "", "", ""])
    return b.getvalue()
