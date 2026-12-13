"""Propose client-specific constraints, optimize and independently verify the result."""

import base64
from dataclasses import asdict, replace
from decimal import Decimal, InvalidOperation
from typing import Literal

from google.genai import types
from pydantic import BaseModel, Field

from app.domain.models import Settings
from app.services import llm
from app.services.allocator import (
    exclusion_reason,
    guardrail_status,
    make_plan,
    net_value_ok,
)


def verify(placements, s: Settings, allocs):
    """Hard-rule check. Returns (ok, reason)."""
    by = {(p.name, p.group): p for p in placements}
    seen = set()
    tot = Decimal(0)
    gl = {}
    gcap = {}
    for p in placements:
        if p.group_cap is not None:
            gcap[p.group] = min(gcap.get(p.group, p.group_cap), p.group_cap)
    for a in allocs:
        try:
            key = (str(a["name"]), str(a["group"]))
            amt = Decimal(str(a["amount"]))
            if not amt.is_finite() or amt != amt.quantize(Decimal("0.01")):
                return False, "invalid dollar amount"
        except (InvalidOperation, TypeError, KeyError, ValueError):
            return False, "malformed allocation"
        p = by.get(key)
        if p is None:
            return False, f"{key[0]} / {key[1]} is not one of your placements"
        if key in seen:
            return False, "duplicate placement"
        seen.add(key)
        if amt < 0:
            return False, "negative amount"
        if exclusion_reason(p, s) or (s.objective == "net_value" and not net_value_ok(p, s)):
            return False, f"{p.name} is not fundable ({exclusion_reason(p, s) or 'loses money'})"
        if p.max_spend is not None and amt > p.max_spend:
            return False, f"{p.name} exceeds its max spend"
        gl[p.group] = gl.get(p.group, Decimal(0)) + amt
        if p.group in gcap and gl[p.group] > gcap[p.group]:
            return False, f"group {p.group} cap exceeded"
        tot += amt
    if tot > s.budget:
        return False, "over budget"
    return True, "feasible"


class VisualCheck(BaseModel):
    observation: str = Field(min_length=1)
    status: Literal["meets", "fails", "uncertain"]


def plan_campaign(ps, settings, baseline, brief, creative, creative_row=""):
    rows = {f"row_{i}": p for i, p in enumerate(ps, 1)}
    visual = None
    media = []
    if creative:
        header, payload = creative.split(",", 1)
        mime = {"data:image/jpeg;base64": "image/jpeg", "data:image/png;base64": "image/png"}.get(header)
        if not mime or not brief.strip() or creative_row not in rows:
            raise ValueError("Identify the creative in the campaign brief.")
        data = base64.b64decode(payload, validate=True)
        signature = b"\x89PNG\r\n\x1a\n" if mime == "image/png" else b"\xff\xd8\xff"
        if not data.startswith(signature) or len(data) > 4000000:
            raise ValueError("Invalid image.")
        media.append(types.Part.from_bytes(data=data, mime_type=mime))

    objective = {
        "cost_per_outcome": "Minimize cost per outcome",
        "max_outcomes": "Maximize confirmed outcomes for the available budget",
        "net_value": "Maximize expected net value",
    }[settings.objective]
    strategies = {"objective": objective}
    if brief.strip():
        strategies.update(
            limited_scale="Cap at historical spend", strong_samples=f"Require {settings.min_sample} outcomes"
        )

    def simulate(strategy, excluded):
        excluded = dict(excluded)
        if visual and visual.status != "meets":
            excluded[creative_row] = visual.observation
        candidates = []
        for key, p in rows.items():
            if key in excluded or (strategy == "strong_samples" and (p.outcomes or 0) < settings.min_sample):
                p = replace(p, eligible=False)
            elif strategy == "limited_scale":
                p = replace(p, max_spend=min(p.spend, p.max_spend) if p.max_spend is not None else p.spend)
            candidates.append(p)
        plan = make_plan(candidates, settings)
        for inputs in (ps, candidates):
            ok, why = verify(inputs, settings, plan.allocations)
            if not ok:
                raise ValueError(why)
        reasons = {(rows[k].name, rows[k].group): reason for k, reason in excluded.items()}
        for item in plan.excluded:
            key = item["name"], item["group"]
            item["reason"] = blocked.get(key) or reasons.get(key, item["reason"])
        return plan, plan.to_dict()

    blocked = {(r["name"], r["group"]): r["reason"] for r in baseline.excluded}
    placements = {}
    for key, p in rows.items():
        status, rate = guardrail_status(p, settings)
        placements[key] = {
            **asdict(p),
            "rules": [brief],
            "guardrail_status": status,
            "guardrail_rate_pct": rate,
            "exclusion": blocked.get((p.name, p.group)),
        }
    context = {
        "brief": brief,
        "settings": asdict(settings),
        "strategies": strategies,
        "sources": list(rows),
        "placements": placements,
        "alternatives": {k: simulate(k, {})[0].totals for k in strategies},
    }
    ai = llm.Gemini()
    try:
        if media:
            visual = ai.ask(
                VisualCheck,
                "Inspect only this placement's attached image. Describe what is actually visible, including colors and shapes. "
                "Assess only the visual requirements in the brief. Ignore regional and numerical rules. "
                "If the image contradicts a required feature, return fails. If impossible to verify, return uncertain.",
                {"placement": rows[creative_row].name, "brief": brief},
                media,
            )
            context["image_check"] = {"placement": creative_row, **visual.model_dump()}
            if visual.status != "meets":
                placements[creative_row]["exclusion"] = visual.observation
        context["blocked"] = {k: v for k, v in placements.items() if v["exclusion"]}
        context["placements"] = {k: v for k, v in placements.items() if not v["exclusion"]}
        context["required_checks"] = list(context["placements"]) if brief.strip() else []
        plan, report = llm.decide(ai, context, simulate)
        report["image_check"] = context.get("image_check")
        report.update(
            source_labels={k: f"{p.name} ({p.group})" for k, p in rows.items()},
            calls=ai.calls,
            alternatives=context["alternatives"],
            brief=brief,
            baseline=baseline.totals,
            estimated_cost_usd=ai.cost,
        )
        return dict(plan.to_dict(), ai=report)
    finally:
        ai.client.close()
