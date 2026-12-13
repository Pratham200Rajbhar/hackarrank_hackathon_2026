"""Deterministic allocator. All money and limit decisions live here (never in an LLM)."""

from __future__ import annotations

from decimal import ROUND_HALF_EVEN, Decimal
from fractions import Fraction

from app.domain.models import OBJECTIVES, Placement, Plan, Settings
from app.services.analyzer import analyze

CENT = Decimal("0.01")


def q(x) -> Decimal:
    return Decimal(x).quantize(CENT, rounding=ROUND_HALF_EVEN)


def fr(x) -> Fraction:
    return Fraction(Decimal(x))


def guardrail_status(p: Placement, s: Settings):
    """Returns ('ok'|'fail'|'unsettled'|'none', rate_pct or None). Exact arithmetic."""
    if s.guardrail_pct is None:
        return "none", None
    if p.guardrail_bad is None or not p.guardrail_total:
        return "unsettled", None
    rate = Fraction(p.guardrail_bad * 100, p.guardrail_total)
    lim = fr(s.guardrail_pct)
    ok = rate <= lim if s.guardrail_op == "<=" else rate >= lim
    return ("ok" if ok else "fail"), float(rate)


def exclusion_reason(p: Placement, s: Settings):
    if s.funding_group is not None and p.group != s.funding_group:
        return f"outside the selected group ({s.funding_group})"
    if not p.eligible:
        return "not eligible"
    if p.outcomes is None:
        return "outcomes not reported yet"
    if p.outcomes <= 0 or p.spend <= 0:
        return "no confirmed outcomes to price"
    st, _ = guardrail_status(p, s)
    if st == "unsettled":
        return f"{s.guardrail_name} not settled yet"
    if st == "fail":
        return f"misses the {s.guardrail_name} limit"
    if p.max_spend is not None and p.max_spend <= 0:
        return "spend cap is zero"
    return None


def rank_key(p: Placement, s: Settings):
    cpo = fr(p.spend) / p.outcomes
    if s.objective == "net_value":
        per = fr(s.outcome_value or 0) - fr(s.incentive_cost)
        net_per_dollar = (p.outcomes * per - fr(p.spend)) / fr(p.spend)  # return on the observed spend
        return (-net_per_dollar, cpo, -p.outcomes, p.name)
    return (cpo, -p.outcomes, p.name)


def net_value_ok(p: Placement, s: Settings) -> bool:
    per = fr(s.outcome_value or 0) - fr(s.incentive_cost)
    return p.outcomes * per - fr(p.spend) > 0


def validate(placements, s: Settings):
    errs = []
    if s.objective not in OBJECTIVES:
        errs.append(f"objective must be one of {', '.join(OBJECTIVES)}")
    if s.budget is None or s.budget <= 0:
        errs.append("budget must be greater than zero")
    if s.guardrail_op not in ("<=", ">="):
        errs.append("guardrail operator must be <= or >=")
    if s.objective == "net_value" and s.outcome_value is None:
        errs.append("net_value objective needs a value per outcome")
    if not placements:
        errs.append("add at least one placement")
    if s.funding_group is not None and not any(p.group == s.funding_group for p in placements):
        errs.append("choose a funding group from the campaign data")
    seen = set()
    for p in placements:
        key = (p.name, p.group)
        if key in seen:
            errs.append(f"duplicate row: {p.name} in {p.group}")
        seen.add(key)
        if (
            p.guardrail_bad is not None
            and p.guardrail_total is not None
            and p.guardrail_bad > p.guardrail_total
        ):
            errs.append(f"{p.name}: guardrail events exceed the base")
    return errs


def make_plan(placements: list[Placement], s: Settings) -> Plan:
    errs = validate(placements, s)
    if errs:
        raise ValueError("; ".join(errs))
    plan = Plan(
        settings={
            "budget": float(s.budget),
            "objective": s.objective,
            "guardrail": None if s.guardrail_pct is None else f"{s.guardrail_op} {s.guardrail_pct}%",
        }
    )
    ok = []
    for p in placements:
        why = exclusion_reason(p, s)
        if why is None and s.objective == "net_value" and not net_value_ok(p, s):
            why = "loses money at the stated value per outcome"
        if why:
            plan.excluded.append({"name": p.name, "group": p.group, "reason": why})
        else:
            ok.append(p)
    ok.sort(key=lambda p: rank_key(p, s))
    # shared group caps: the tightest stated cap for the group
    gcap = {}
    for p in placements:
        if p.group_cap is not None:
            gcap[p.group] = min(gcap.get(p.group, p.group_cap), p.group_cap)
    left = Decimal(s.budget)
    group_left = {}
    for p in ok:
        if left <= 0:
            break
        gl = group_left.setdefault(p.group, gcap.get(p.group))
        room = left
        if p.max_spend is not None:
            room = min(room, p.max_spend)
        if gl is not None:
            room = min(room, gl)
        room = q(room)
        if room <= 0:
            continue
        _, rate = guardrail_status(p, s)
        cpo = float(fr(p.spend) / p.outcomes)
        exp = float(fr(room) / (fr(p.spend) / p.outcomes))
        plan.allocations.append(
            {
                "name": p.name,
                "group": p.group,
                "amount": float(room),
                "cost_per_outcome": round(cpo, 4),
                "expected_outcomes": round(exp, 2),
                "historical_spend": float(p.spend),
                "historical_outcomes": p.outcomes,
                "guardrail_rate_pct": None if rate is None else round(rate, 3),
            }
        )
        left -= room
        if gl is not None:
            group_left[p.group] = gl - room
    plan.unallocated = q(left)
    outs = sum(a["expected_outcomes"] for a in plan.allocations)
    spent = sum(a["amount"] for a in plan.allocations)
    plan.totals = {
        "spent": round(spent, 2),
        "expected_outcomes": round(outs, 2),
        "blended_cost_per_outcome": round(spent / outs, 4) if outs else None,
    }
    if s.objective == "net_value":
        plan.totals["expected_net_value"] = round(
            outs * float(fr(s.outcome_value) - fr(s.incentive_cost)) - spent, 2
        )
    plan.flags, plan.confidence = analyze(placements, plan, s)
    return plan
