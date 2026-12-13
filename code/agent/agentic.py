"""Agentic review layer: deterministic risk analysis + LLM proposal that code verifies.

The engine produces the plan. `analyze` adds risk flags and a confidence level. The LLM agent
(Gemini) independently proposes an allocation and a plain-English summary from a compact evidence
pack; `verify_proposal` re-checks every rule in code (budget, caps, eligibility, limit met) and
scores it. A proposal is only ever adopted if it is feasible AND strictly better on the objective.
"""
import json, os, re, hashlib
from .engine import meets, rnd
from . import llm

MIN_SAMPLE = 30


def _score(req, p, usd):
    """Objective score of putting `usd` into placement p (higher is better)."""
    if p.cpo is None: return 0.0
    outs = usd / p.cpo
    if req["objective"] == "net_value":
        v = float(req.get("outcome_value_usd") or 0) - float(req.get("incentive_cost_usd") or 0)
        return outs * v - usd
    return outs


def analyze(plan):
    req, P, al = plan["req"], plan["P"], plan["alloc"]
    flags = []
    funded = {(p.ad_id, p.scope_id) for p, _ in al}
    for p, a in al:
        if p.outcomes is not None and p.outcomes < MIN_SAMPLE:
            flags.append({"level": "warn", "code": "small_sample", "text": f"{p.ad_id} is funded on only {p.outcomes} confirmed outcomes; its cost per outcome may not hold."})
        if p.sec_rate is not None and req.get("secondary_limit_pct") is not None:
            gap = abs(float(p.sec_rate) - float(req["secondary_limit_pct"]))
            if gap <= 0.5:
                flags.append({"level": "warn", "code": "near_limit", "text": f"{p.ad_id} sits {gap:.2f} points from the {req['secondary_limit_pct']}% limit."})
    cands = [p for p in P if p.eligible_scope and p.cpo is not None and p.cap > 0]
    if al and cands:
        best = min(p.cpo for p in cands if meets(p, req) is True) if any(meets(p, req) is True for p in cands) else None
        tied = [p for p in cands if best is not None and meets(p, req) is True and abs(p.cpo - best) < 1e-12]
        if len(tied) > 1:
            flags.append({"level": "info", "code": "tie", "text": f"{len(tied)} placements tie on the best cost per outcome; ties are broken by volume, then id."})
    pend = [p for p in cands if meets(p, req) is None and (p.ad_id, p.scope_id) not in funded]
    if pend and al:
        worst_funded = max(p.cpo for p, _ in al)
        cheaper = [p for p in pend if p.cpo < worst_funded]
        if cheaper:
            flags.append({"level": "warn", "code": "cheaper_pending", "text": "Cheaper option(s) held back only because the secondary result is unsettled: " + ", ".join(f"{p.ad_id}" for p in cheaper) + ". Revisit when it settles."})
    if not al:
        flags.append({"level": "warn", "code": "no_allocation", "text": "Nothing could be funded on the evidence available at the cutoff."})
    if plan["left"] > 0.005 and al:
        flags.append({"level": "info", "code": "unallocated", "text": f"${rnd(plan['left'])} left unallocated (caps or evidence)."})
    warns = sum(f["level"] == "warn" for f in flags)
    conf = "low" if (warns >= 2 or not al) else "medium" if warns == 1 else "high"
    return flags, conf


def candidates(plan):
    req = plan["req"]; out = []
    for p in plan["P"]:
        m = meets(p, req)
        out.append({"ad_id": p.ad_id, "scope_id": p.scope_id, "eligible_scope": p.eligible_scope,
                    "cap_usd": None if p.cap >= 1e17 else round(p.cap, 2), "confirmed_outcomes": p.outcomes,
                    "spend_usd": round(p.spend, 2), "cost_per_outcome": None if p.cpo is None else round(p.cpo, 4),
                    "secondary_rate_pct": None if p.sec_rate is None else round(float(p.sec_rate), 3),
                    "meets_limit": m})
    return out


def verify_proposal(plan, prop):
    """Re-check an LLM proposal against hard rules. Returns (ok, reason, score)."""
    req = plan["req"]; by = {(p.ad_id, p.scope_id): p for p in plan["P"]}
    try:
        rows = [(str(r["ad_id"]), str(r["scope_id"]), round(float(r["usd"]), 2)) for r in prop["allocations"]]
    except Exception:
        return False, "malformed proposal", None
    if plan["mode"] != "rank":
        return False, f"{plan['mode']}-mode cases are decided by the engine only", None
    tot = 0.0; used = {}; seen = set(); score = 0.0
    for ad, sc, usd in rows:
        p = by.get((ad, sc))
        if p is None: return False, f"{ad}/{sc} is not a known placement", None
        if (ad, sc) in seen: return False, "duplicate placement", None
        seen.add((ad, sc))
        if usd < 0: return False, "negative amount", None
        if not p.eligible_scope: return False, f"{sc} is not eligible", None
        if meets(p, req) is not True: return False, f"{ad} does not clear the secondary limit", None
        if p.ad_cap is not None and usd > p.ad_cap + 1e-6: return False, f"{ad} exceeds its ad limit", None
        used[sc] = used.get(sc, 0.0) + usd
        if used[sc] > (p.scope_cap if p.scope_cap is not None else 1e18) + 1e-6: return False, f"{sc} scope cap exceeded", None
        tot += usd; score += _score(req, p, usd)
    if tot > float(req["budget_usd"]) + 1e-6: return False, "over budget", None
    return True, "feasible", score


SYSTEM = ("You are a marketing budget analyst agent. You receive one request and a table of candidate placements "
          "built only from evidence available at the cutoff. Propose how to split the budget, obeying: budget total, "
          "each placement's cap_usd (scope caps are shared by ads in the same scope), eligible_scope must be true, "
          "meets_limit must be true (null means unsettled: never fund it). Optimise the stated objective. "
          "Reply with JSON only: {\"allocations\":[{\"ad_id\":\"\",\"scope_id\":\"\",\"usd\":0}],"
          "\"summary\":\"3 sentences for a non-technical manager, using only numbers from the table\","
          "\"risks\":[\"short strings\"]}")


def llm_review(plan, flags):
    req = plan["req"]
    pack = {"question": req["question"][:1500], "budget_usd": req["budget_usd"], "objective": req["objective"],
            "secondary": f"{req['secondary_metric']} {req['secondary_operator']} {req['secondary_limit_pct']}%",
            "outcome_value_usd": req.get("outcome_value_usd"), "incentive_cost_usd": req.get("incentive_cost_usd"),
            "candidates": candidates(plan)}
    text = json.dumps(pack)
    out, i, o = llm._call_json(SYSTEM, text)
    try:
        prop = json.loads(re.sub(r"^```(?:json)?|```$", "", out.strip()).strip())
    except Exception:
        prop = {"allocations": [], "summary": out[:600], "risks": []}
    ok, why, score = verify_proposal(plan, prop)
    known = {x.rstrip("0").rstrip(".") if "." in x else x for x in re.findall(r"\d+(?:\.\d+)?", text + json.dumps(prop.get("allocations", [])))}
    def norm(x): return x.rstrip("0").rstrip(".") if "." in x else x
    nums = {norm(x) for x in re.findall(r"\d+(?:\.\d+)?", prop.get("summary", ""))}
    unknown = sorted(nums - known)
    eng = sum(_score(req, p, a) for p, a in plan["alloc"])
    verdict = ("matches_engine" if ok and abs(score - eng) < 1e-6 else
               "better_than_engine" if ok and score > eng + 1e-6 else
               "worse_than_engine" if ok else "rejected")
    return {"model": llm.MODEL, "proposal": prop.get("allocations", []), "summary": prop.get("summary", ""),
            "risks": prop.get("risks", []), "summary_numbers_checked": not unknown, "unsupported_numbers": unknown, "verified": ok, "reason": why, "verdict": verdict,
            "engine_score": round(eng, 4), "proposal_score": None if score is None else round(score, 4),
            "tokens": [i, o]}
