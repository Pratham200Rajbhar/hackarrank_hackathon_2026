"""Review agent: an LLM proposes its own split; code verifies every rule before it counts."""
from __future__ import annotations
import json, re
from decimal import Decimal
from app.services import llm
from app.services.allocator import exclusion_reason, fr, net_value_ok
from app.domain.models import Placement, Settings

SYSTEM = ("You are a careful marketing budget analyst. You get a budget, an objective, and a table of placements built from the "
          "user's own data. Propose how to split the budget. Rules: total must not exceed the budget; never exceed a placement's "
          "max_spend; placements in the same group share group_cap; use only placements where fundable is true. Optimise the objective. "
          "Reply with JSON only: {\"allocations\":[{\"name\":\"\",\"group\":\"\",\"amount\":0}],"
          "\"summary\":\"3 short sentences for a non-technical manager using only numbers from the table\","
          "\"risks\":[\"short strings\"]}")


def _pack(placements, s: Settings):
    rows = []
    for p in placements:
        why = exclusion_reason(p, s)
        rows.append({"name": p.name, "group": p.group, "historical_spend": float(p.spend), "outcomes": p.outcomes,
                     "guardrail_bad": p.guardrail_bad, "guardrail_total": p.guardrail_total,
                     "max_spend": None if p.max_spend is None else float(p.max_spend),
                     "group_cap": None if p.group_cap is None else float(p.group_cap),
                     "fundable": why is None, "reason_if_not": why})
    return {"budget": float(s.budget), "objective": s.objective,
            "guardrail": None if s.guardrail_pct is None else f"{s.guardrail_op} {s.guardrail_pct}%",
            "value_per_outcome": None if s.outcome_value is None else float(s.outcome_value),
            "cost_per_outcome_extra": float(s.incentive_cost), "placements": rows}


def score(placements, s: Settings, allocs):
    by = {(p.name, p.group): p for p in placements}; total = 0.0
    for a in allocs:
        p = by[(a["name"], a["group"])]
        outs = float(fr(a["amount"]) / (fr(p.spend) / p.outcomes))
        total += outs * float(fr(s.outcome_value or 0) - fr(s.incentive_cost)) - a["amount"] if s.objective == "net_value" else outs
    return total


def verify(placements, s: Settings, allocs):
    """Hard-rule check. Returns (ok, reason)."""
    by = {(p.name, p.group): p for p in placements}; seen = set(); tot = Decimal(0); gl = {}
    gcap = {}
    for p in placements:
        if p.group_cap is not None: gcap[p.group] = min(gcap.get(p.group, p.group_cap), p.group_cap)
    for a in allocs:
        try: key = (str(a["name"]), str(a["group"])); amt = Decimal(str(a["amount"]))
        except Exception: return False, "malformed allocation"
        p = by.get(key)
        if p is None: return False, f"{key[0]} / {key[1]} is not one of your placements"
        if key in seen: return False, "duplicate placement"
        seen.add(key)
        if amt < 0: return False, "negative amount"
        if exclusion_reason(p, s) or (s.objective == "net_value" and not net_value_ok(p, s)): return False, f"{p.name} is not fundable ({exclusion_reason(p, s) or 'loses money'})"
        if p.max_spend is not None and amt > p.max_spend: return False, f"{p.name} exceeds its max spend"
        gl[p.group] = gl.get(p.group, Decimal(0)) + amt
        if p.group in gcap and gl[p.group] > gcap[p.group]: return False, f"group {p.group} cap exceeded"
        tot += amt
    if tot > s.budget: return False, "over budget"
    return True, "feasible"


def review(placements, s: Settings, plan):
    pack = _pack(placements, s); text = json.dumps(pack)
    out, tin, tout = llm.chat(SYSTEM, text)
    try: prop = json.loads(re.sub(r"^```(?:json)?|```$", "", out.strip()).strip())
    except Exception: prop = {"allocations": [], "summary": out[:600], "risks": []}
    allocs = prop.get("allocations") or []
    ok, why = verify(placements, s, allocs)
    eng = score(placements, s, plan.allocations)
    sc = score(placements, s, allocs) if ok else None
    verdict = ("matches_engine" if ok and abs(sc - eng) < 1e-6 else "better_than_engine" if ok and sc > eng + 1e-6
               else "worse_than_engine" if ok else "rejected")
    norm = lambda x: x.rstrip("0").rstrip(".") if "." in x else x
    num = lambda t: {norm(x) for x in re.findall(r"\d+(?:\.\d+)?", t)}
    try: total = sum(Decimal(str(a['amount'])) for a in allocs)
    except Exception: total = Decimal(0)
    derived = {norm(str(total.normalize())) if total else '0', norm(str(total)), str(int(total))}  # the plan's own total is allowed
    unknown = sorted(num(prop.get("summary", "")) - num(text) - num(json.dumps(allocs)) - derived)
    return {"model": llm.model(), "proposal": allocs, "summary": prop.get("summary", ""), "risks": prop.get("risks", []),
            "verified": ok, "reason": why, "verdict": verdict, "engine_score": round(eng, 4),
            "proposal_score": None if sc is None else round(sc, 4), "unsupported_numbers": unknown, "tokens": [tin, tout]}
