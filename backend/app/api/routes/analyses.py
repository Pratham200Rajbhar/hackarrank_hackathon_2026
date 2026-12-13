import csv
import io

from fastapi import APIRouter, HTTPException
from fastapi.responses import PlainTextResponse

from app.db import repository as repo
from app.schemas.analysis import AnalysisCreate, ValidateIn
from app.services import agent, llm
from app.services.csv_import import parse_placements_csv
from app.services.planning import compute, to_settings

router = APIRouter()


def _summary(a: dict) -> dict:
    return {
        "id": a["id"],
        "created": a["created"],
        "title": a["title"],
        "plan": a["plan"],
    }


def _or_404(aid: str) -> dict:
    a = repo.get(aid)
    if not a:
        raise HTTPException(404, "analysis not found")
    return a


@router.post("/validate")
def validate(body: ValidateIn):
    ps, errs = parse_placements_csv(body.csv)
    f = lambda v: None if v is None else float(v)
    return {
        "rows": [
            {
                "name": p.name,
                "group": p.group,
                "spend": float(p.spend),
                "outcomes": p.outcomes,
                "guardrail_bad": p.guardrail_bad,
                "guardrail_total": p.guardrail_total,
                "max_spend": f(p.max_spend),
                "group_cap": f(p.group_cap),
                "eligible": p.eligible,
            }
            for p in ps
        ],
        "errors": errs,
    }


@router.post("/analyses")
def create(body: AnalysisCreate):
    ps, baseline = compute(body.csv, body.settings)
    if not body.use_gemini:
        if body.brief or body.creative:
            raise HTTPException(422, "Local baseline only processes the CSV and numeric settings.")
        result = dict(baseline.to_dict(), mode="local")
    else:
        result = _gemini_plan(body, ps, baseline)
    aid = repo.insert(body.title.strip() or "Untitled analysis", body.csv, body.settings.model_dump(), result)
    return repo.get(aid)


def _gemini_plan(body, ps, baseline):
    if not llm.available():
        raise HTTPException(503, "Set GEMINI_API_KEY in backend/.env and restart.")
    try:
        return agent.plan_campaign(
            ps, to_settings(body.settings), baseline, body.brief, body.creative, body.creative_row
        )
    except ValueError as e:
        raise HTTPException(422, "Check the uploaded creative and campaign settings.") from e
    except RuntimeError as e:
        raise HTTPException(502, str(e)) from e
    except Exception:
        raise HTTPException(
            502, "Gemini analysis unavailable. Check connectivity and configuration."
        ) from None


@router.get("/analyses")
def list_all():
    return [_summary(a) for a in repo.list_all()]


@router.get("/analyses/{aid}")
def get_one(aid: str):
    return _or_404(aid)


@router.delete("/analyses/{aid}")
def delete(aid: str):
    _or_404(aid)
    repo.delete(aid)
    return {"deleted": aid}


@router.get("/analyses/{aid}/plan.csv", response_class=PlainTextResponse)
def plan_csv(aid: str):
    p = _or_404(aid)["plan"]
    b = io.StringIO()
    w = csv.writer(b, lineterminator="\n")
    w.writerow(["name", "group", "amount", "cost_per_outcome", "expected_outcomes", "guardrail_rate_pct"])
    for x in p["allocations"]:
        w.writerow(
            [
                x["name"],
                x["group"],
                x["amount"],
                x["cost_per_outcome"],
                x["expected_outcomes"],
                x["guardrail_rate_pct"],
            ]
        )
    w.writerow(["UNALLOCATED", "", p["unallocated"], "", "", ""])
    return PlainTextResponse(
        b.getvalue(),
        media_type="text/csv",
        headers={"Content-Disposition": 'attachment; filename="plan.csv"'},
    )
