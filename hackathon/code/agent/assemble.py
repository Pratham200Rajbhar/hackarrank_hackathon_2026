from .engine import meets, rnd
from .plan import sc_name
from .writer import (
    J,
    allocations,
    analyzed_comparisons,
    creative_and_test,
    decision_metrics,
    label,
    nice,
)


def evidence_refs(plan, extra):
    req = plan["req"]
    refs = [
        {
            "source_id": req["case_id"],
            "detail": f"{label(req['objective'])} for {label(req['success_event'])}. Budget ${rnd(float(req['budget_usd']))}, evidence cutoff {nice(req['as_of'])}, {label(req['secondary_metric'])} {req['secondary_operator']} {req['secondary_limit_pct']}%.",
        }
    ]
    used_scopes = {p.scope_id for p, _ in plan["alloc"]} | {p.scope_id for p in plan["P"]}
    for sid, sc in sorted(plan["scopes"].items()):
        if sid not in used_scopes:
            continue
        refs.append(
            {
                "source_id": sid,
                "detail": f"{'Eligible' if sc['eligible'] else 'Ineligible'} placement in {sc_name(sc)} on {sc['channel']}, audience {sc['audience']}. Spend cap {('$' + str(rnd(sc['max_spend_usd']))) if sc['max_spend_usd'] is not None else 'none'}.",
            }
        )
    for p in sorted(plan["P"], key=lambda p: (p.scope_id, p.ad_id)):
        loc = sc_name(plan["scopes"][p.scope_id])
        for rid, did, cnt in p.out_refs:
            refs.append(
                {
                    "source_id": rid,
                    "detail": f"{loc} qualifying outcome report for {p.ad_id}: {cnt} on delivery {did}",
                }
            )
        for rid, did, num, den in p.sec_refs:
            if num is None:
                refs.append(
                    {
                        "source_id": rid,
                        "detail": f"{label(req['secondary_metric']).capitalize()} for {p.ad_id} in {loc} was pending at the cutoff"
                        + (f", settling {nice(p.sec_pending_settles)}" if p.sec_pending_settles else ""),
                    }
                )
            else:
                refs.append(
                    {
                        "source_id": rid,
                        "detail": f"{label(req['secondary_metric']).capitalize()} for {p.ad_id} in {loc} was {num} of {den}",
                    }
                )
        if p.limit_ref:
            refs.append(
                {"source_id": p.limit_ref, "detail": f"{p.ad_id} in {loc} limited to ${rnd(p.ad_cap)}"}
            )
    if plan.get("audit"):
        au = plan["audit"]
        refs.append(
            {
                "source_id": au["scope"],
                "detail": f"Audit cohort for {au['ad']}: best {rnd(au['best'])}%, worst {rnd(au['worst'])}%, tolerates {au['tolerate']} additional misroutes",
            }
        )
    for p in plan["P"]:
        refs.append({"source_id": p.ad_id, "detail": f"Catalog creative for {p.ad_id} in {p.scope_id}"})
        for d in p.deliveries:
            refs.append(
                {
                    "source_id": d["delivery_id"],
                    "detail": f"{p.ad_id} ran in {sc_name(plan['scopes'][p.scope_id])} on {nice(d['delivery_date'])}: ${rnd(d['spend_usd'])} spent, {d['impressions']:,} impressions, {d['clicks']} clicks",
                }
            )
    seen = set()
    out = []
    for r in refs + extra:
        k = (r["source_id"], r["detail"])
        if k not in seen:
            seen.add(k)
            out.append(r)
    return out


def rationale(plan):
    req = plan["req"]
    al = plan["alloc"]
    sec = label(req["secondary_metric"])
    parts = []
    if plan["mode"] == "block":
        rows = sorted(plan["block_rows"], key=lambda r: (r["p"].scope_id, r["p"].ad_id))
        desc = "; ".join(
            f"{r['p'].ad_id} in {sc_name(plan['scopes'][r['p'].scope_id])}: signed ${rnd(r['price'])} block → {r['proj']} projected outcomes"
            + (f", net ${rnd(r['net'])}" if r["net"] is not None else "")
            + ("" if r["ok"] else " (not eligible: limit or cap not met)")
            for r in rows
        )
        parts.append(
            "Blocks are indivisible and only one can be booked; projections use floor(block price ÷ historical spend × historical outcomes). "
            + desc
            + "."
        )
        if not al:
            parts.append("No block clears the secondary limit with positive value, so nothing is booked.")
    if plan["mode"] == "options" and plan["trace"].get("options_info"):
        oi = plan["trace"]["options_info"]
        if isinstance(oi, dict) and oi.get("chosen"):
            parts.append(
                f"Chosen option set: {', '.join(oi['chosen'])} for {oi['orders']} projected orders at ${rnd(oi['spend'])}; the combined rollout uninstall rate is {rnd(100.0 * oi['un'] / oi['ins'])}% ({oi['un']} of {oi['ins']}), which meets the {req['secondary_limit_pct']}% limit even though one option alone does not. The bundle overlaps both standalone buys, so it cannot be combined with them."
            )
    if al:
        bits = []
        for p, a in al:
            v = (
                f"${rnd(p.cpo):.2f} per outcome"
                if req["objective"] != "net_value" and p.cpo is not None
                else (
                    f"net ${rnd(plan['net_of'](p))}"
                    if req["objective"] == "net_value" and plan["net_of"](p) is not None
                    else f"{p.outcomes} outcomes"
                )
            )
            bits.append(
                f"{p.ad_id} in {sc_name(plan['scopes'][p.scope_id])} (${rnd(a)}, {v}, {sec} {rnd(p.sec_rate)}%)"
            )
        parts.append(
            "Fund "
            + "; ".join(bits)
            + f". Each passes the {req['secondary_operator']} {req['secondary_limit_pct']}% limit on settled reports."
        )
    else:
        parts.append("No placement is supported at the cutoff, so the full budget stays unallocated.")
    fails = [p for p in plan["P"] if meets(p, req) is False and p.eligible_scope]
    au_ = plan.get("audit")
    pend = [
        p
        for p in plan["P"]
        if meets(p, req) is None
        and p.eligible_scope
        and p.cap > 0
        and not (au_ and p.ad_id == au_["ad"] and p.scope_id == au_["scope"])
    ]
    inel = {
        f"{sc_name(plan['scopes'][p.scope_id])} ({p.scope_id})"
        for p in plan["P"]
        if not plan["scopes"][p.scope_id]["eligible"]
    }
    if fails:
        parts.append(
            "Excluded for missing the limit: "
            + ", ".join(
                sorted(
                    {
                        f"{p.ad_id} in {sc_name(plan['scopes'][p.scope_id])} ({rnd(p.sec_rate)}%)"
                        for p in fails
                    }
                )
            )
            + "."
        )
    if pend:
        parts.append(
            "Not funded because the secondary result is not settled by "
            + nice(req["as_of"])
            + ": "
            + ", ".join(sorted({f"{p.ad_id} in {sc_name(plan['scopes'][p.scope_id])}" for p in pend}))
            + "."
        )
    if inel:
        parts.append("Ineligible placements excluded: " + ", ".join(sorted(inel)) + ".")
    if plan["left"] > 0.005:
        parts.append(
            f"${rnd(plan['left'])} stays unallocated because spend caps or evidence do not support more."
        )
    ap = plan.get("approval")
    if ap:
        parts.append(
            f"Placement approval requires “{ap['phrase']}”; only {', '.join(ap['approved'])} matches that creative (image file and copy), so the other variant(s) are not funded even where cost is equal."
        )
    au = plan.get("audit")
    if au:
        parts.append(
            f"Worst-case audit for {au['ad']}: {au['adj_mis']} misroutes among {au['adjudicated']} adjudicated checkouts and {au['unresolved']} unresolved on a fixed {au['total']}-checkout cohort gives a best case of {rnd(au['best'])}% and a worst case of {rnd(au['worst'])}% against the {req['secondary_limit_pct']}% limit; it can tolerate {au['tolerate']} more misroute(s). "
            + (
                "The worst case passes, so the Spanish variant can be funded."
                if au["passes"]
                else "The worst case fails, so the Spanish variant is not funded."
            )
            + " A final adjudication of the unresolved checkouts after the cutoff would change this."
        )
    parts += plan.get("bnotes", [])
    return " ".join(parts)


def build_row(plan, st):
    plan["_st"] = st
    from .benchmark import benchmark_notes

    recs, comps, extra = creative_and_test(plan)
    bnotes, bev, brecs = benchmark_notes(plan)
    extra += plan.get("segment_evidence", [])
    extra += bev
    recs = brecs if brecs else recs
    plan["bnotes"] = bnotes
    ab = analyzed_comparisons(plan)
    for c in ab:
        extra.append({"source_id": c["comparison_id"], "detail": f"Completed comparison: {c['varied'][0]}"})
    from .writer import language_comparison

    lc, lev = ([], []) if ab else language_comparison(plan)
    extra += lev
    comps = ab + lc + comps
    row = {
        "case_id": plan["req"]["case_id"],
        "allocations_json": J(allocations(plan)),
        "unallocated_budget_usd": rnd(plan["left"]),
        "decision_metrics_json": J(decision_metrics(plan)),
        "creative_recommendations_json": J(recs),
        "comparisons_json": J(comps),
        "evidence_refs_json": J(evidence_refs(plan, extra)),
        "rationale": rationale(plan),
    }
    return row
