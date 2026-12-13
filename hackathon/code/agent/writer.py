"""Turn a decision into the 8 output columns."""

import json
import math
import re
from datetime import date
from fractions import Fraction

from .engine import OPS, meets, rnd
from .parse import parse_test_terms, result_date
from .plan import fmt_ms

J = lambda o: json.dumps(o, ensure_ascii=False, separators=(",", ":"))
MNAME = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def nice(d):  # 2026-06-05 -> Jun 5
    y, m, dd = d.split("-")
    return f"{MNAME[int(m) - 1]} {int(dd)}"


def label(metric):
    return metric.replace("_", " ")


def money(x):
    x = rnd(x)
    return f"${x:,.2f}".rstrip("0").rstrip(".") if isinstance(x, float) else f"${x:,}"


def primary_obj(plan, p):
    req = plan["req"]
    obj = req["objective"]
    if obj == "cost_per_outcome":
        return {
            "name": "cost_per_outcome",
            "unit": "USD",
            "value": rnd(p.cpo) if p.cpo is not None else None,
            "status": "confirmed"
            if p.cpo is not None
            else ("pending" if p.outcome_status == "pending" else "unavailable"),
        }
    if obj == "max_confirmed_outcomes":
        return {
            "name": "max_confirmed_outcomes",
            "unit": "count",
            "value": p.outcomes,
            "status": p.outcome_status if p.outcomes is not None else "pending",
        }
    n = plan["net_of"](p)
    return {
        "name": "net_value",
        "unit": "USD",
        "value": rnd(n),
        "status": p.outcome_status if n is not None else "unavailable",
    }


def secondary_obj(plan, p):
    req = plan["req"]
    m = meets(p, req)
    au = plan.get("audit")
    if au and au["ad"] == p.ad_id and au["scope"] == p.scope_id:
        return {
            "name": req["secondary_metric"],
            "unit": "percent",
            "value": rnd(au["worst"]),
            "status": "partial_window",
            "best_case_value": rnd(au["best"]),
            "worst_case_value": rnd(au["worst"]),
            "max_additional_misroutes": au["tolerate"],
            "limit": float(req["secondary_limit_pct"]),
            "operator": req["secondary_operator"],
            "meets_limit": au["passes"],
        }
    return {
        "name": req["secondary_metric"],
        "unit": "percent",
        "value": rnd(p.sec_rate) if p.sec_rate is not None else None,
        "status": p.sec_status,
        "limit": float(req["secondary_limit_pct"])
        if "." in str(req["secondary_limit_pct"])
        else int(float(req["secondary_limit_pct"])),
        "operator": req["secondary_operator"],
        "meets_limit": m,
    }


def decision_metrics(plan):
    out = []
    brows = {(r["p"].ad_id, r["p"].scope_id): r for r in plan.get("block_rows", [])}
    for p in sorted(plan["P"], key=lambda p: (p.scope_id, p.ad_id)):
        b = brows.get((p.ad_id, p.scope_id))
        if b:
            req = plan["req"]
            if req["objective"] == "net_value":
                prim = {
                    "name": "net_value",
                    "unit": "USD",
                    "value": rnd(b["net"]) if b["net"] is not None else None,
                    "status": "projected",
                }
            else:
                prim = {
                    "name": "max_confirmed_outcomes",
                    "unit": "count",
                    "value": b["proj"],
                    "status": "projected",
                }
            out.append(
                {
                    "ad_variant_id": p.ad_id,
                    "scope": {"scope_id": p.scope_id},
                    "spend_usd": rnd(p.spend),
                    "qualifying_outcomes": p.outcomes,
                    "quoted_budget_usd": rnd(b["price"]),
                    "projected_outcomes": b["proj"],
                    "primary": prim,
                    "secondary": secondary_obj(plan, p),
                }
            )
            continue
        out.append(
            {
                "ad_variant_id": p.ad_id,
                "scope": {"scope_id": p.scope_id},
                "spend_usd": rnd(p.spend),
                "qualifying_outcomes": p.outcomes,
                "primary": primary_obj(plan, p),
                "secondary": secondary_obj(plan, p),
            }
        )
    return out


def allocations(plan):
    return [
        {"ad_variant_id": p.ad_id, "scope": {"scope_id": p.scope_id}, "allocation_usd": rnd(a)}
        for p, a in plan["alloc"]
    ]


# ---------------------------------------------------------------- comparisons
def arm_stats(plan, deliveries):
    st, req = plan["_st"], plan["req"]
    spend = sum(st.deliv_by_id[d]["spend_usd"] for d in deliveries)
    outs, pend, num, den, sp = 0, False, 0, 0, False
    refs = []
    for d in deliveries:
        r = st.outcome_reports(d, req["as_of"]).get(req["success_event"])
        if r is None or r["count"] is None:
            pend = True
        else:
            outs += r["count"]
            refs.append(r["report_id"])
        s = st.secondary_report(d, req["secondary_metric"], req["as_of"])
        if s is None or s["numerator"] is None:
            sp = True
            if s:
                refs.append(s["report_id"])
        else:
            num += s["numerator"]
            den += s["denominator"]
            refs.append(s["report_id"])
    return dict(
        spend=spend, outcomes=None if pend else outs, sec_num=None if sp else num, sec_den=den, refs=refs
    )


def analyzed_comparisons(plan):
    st, req = plan["_st"], plan["req"]
    scope_ids = sorted(set(plan["scopes"]))
    seen, out = set(), []
    for sid in scope_ids:
        for d in st.get_deliveries(sid):
            for cid in st.ab_for_delivery(d["delivery_id"]):
                if cid in seen:
                    continue
                arms = st.ab_test(cid)
                if min(r["reported_on"] for rows in arms.values() for r in rows) > req["as_of"]:
                    continue
                seen.add(cid)
                out.append(describe_ab(plan, cid, arms))
    return out


def served_diff(st, a, b):
    """Compare the ads actually served in two arms (ads catalog), not just the recorded design text."""
    A, B = st.ads[a], st.ads[b]
    diffs, same = [], []
    ca, cb = (A["ad_copy"] or "").strip(), (B["ad_copy"] or "").strip()
    if ca != cb:
        if ca and ca in cb:
            diffs.append(("ad copy", f"added opening line “{cb.replace(ca, '').strip()[:140]}”"))
        elif cb and cb in ca:
            diffs.append(("ad copy", f"removed text “{ca.replace(cb, '').strip()[:140]}”"))
        else:
            diffs.append(("ad copy", f"“{first_sentence(ca)[:90]}” versus “{first_sentence(cb)[:90]}”"))
    else:
        same.append("ad copy")
    if (A["cta"] or "") != (B["cta"] or ""):
        diffs.append(("CTA label", f"“{A['cta'] or 'none'}” versus “{B['cta'] or 'none'}”"))
    else:
        same.append("CTA label")
    ma, mb = A["media_path"], B["media_path"]
    if ma != mb:
        kind = lambda m: "video" if m.endswith(".mp4") else ("image" if m else "no media")
        diffs.append(
            ("media asset", f"{kind(ma)} {ma.split('/')[-1][:40]} versus {kind(mb)} {mb.split('/')[-1][:40]}")
        )
    else:
        same.append("media asset")
    return diffs, same


def describe_ab(plan, cid, arms):
    st, req = plan["_st"], plan["req"]
    arm_ids = sorted(arms)
    parts, adof, dscope, ddate, dspend = [], {}, {}, {}, {}
    for a in arm_ids:
        dl = [r["delivery_id"] for r in arms[a]]
        s = arm_stats(plan, dl)
        adof[a] = st.deliv_by_id[dl[0]]["ad_id"]
        dscope[a] = {st.deliv_by_id[d]["scope_id"] for d in dl}
        ddate[a] = sorted({st.deliv_by_id[d]["delivery_date"] for d in dl})
        dspend[a] = round(s["spend"], 2)
        cpo = (
            f"${rnd(s['spend'] / s['outcomes'])} per outcome" if s["outcomes"] else "cost per outcome pending"
        )
        if s["sec_num"] is not None and s["sec_den"]:
            rate = 100 * s["sec_num"] / s["sec_den"]
            ok = OPS[req["secondary_operator"]](
                Fraction(s["sec_num"] * 100, s["sec_den"]), Fraction(str(req["secondary_limit_pct"]))
            )
            sec = f"{label(req['secondary_metric'])} {rnd(rate)}% ({s['sec_num']} of {s['sec_den']}, {'meets' if ok else 'misses'} the {req['secondary_operator']} {req['secondary_limit_pct']}% limit)"
        else:
            sec = f"{label(req['secondary_metric'])} pending at the cutoff"
        n = "pending" if s["outcomes"] is None else s["outcomes"]
        parts.append(
            f"{a} ({adof[a]}, {', '.join(dl)}): spend ${rnd(s['spend'])}, {n} qualifying outcomes, {cpo}; {sec}"
        )
    a0, a1 = arm_ids[0], arm_ids[-1]
    diffs, same = (
        served_diff(st, adof[a0], adof[a1])
        if adof[a0] != adof[a1]
        else ([], ["ad copy", "CTA label", "media asset"])
    )
    fixed = list(same)
    fixed.append("audience and placement" if dscope[a0] == dscope[a1] else "audience (scope differs)")
    if ddate[a0] == ddate[a1]:
        fixed.append("delivery dates")
    if dspend[a0] == dspend[a1]:
        fixed.append("arm spend")
    recorded = arms[a1][0]["changed_element"].split("Arm B contains the change.")[-1].strip()
    sents = [x.strip() for x in re.split(r"(?<=\.)\s", recorded) if x.strip()]
    rec_var = sents[-1].rstrip(".") if sents else recorded
    keys = {k for k, _ in diffs}
    handoff = []
    for s in sents:
        s_ = s.rstrip(".")
        if not re.search(r"handoff|also reports|different languages", s_, re.I) or s_.lower().startswith(
            "use the"
        ):
            continue
        if re.search(r"CTA", s_) and "CTA label" in keys:
            continue
        if re.search(r"language", s_, re.I) and "ad copy" in keys:
            continue
        handoff.append(s_)
    win = {}
    for a in arm_ids:
        segs = [s for d in (r["delivery_id"] for r in arms[a]) for s in st.video_segments(d, req["as_of"])]
        if segs:
            lo = min(s["segment_start_ms"] for s in segs)
            hi = max(s["segment_end_ms"] for s in segs)
            p0 = [s for s in segs if s["segment_start_ms"] == lo][0]["playbacks_at_start"]
            clicks = sum(s["cta_clicks"] or 0 for s in segs)
            win[a] = (lo, hi, p0, clicks, [s["segment_report_id"] for s in segs])
    windows_differ = len(win) == len(arm_ids) and len({(w[0], w[1]) for w in win.values()}) > 1
    presentation = ("changed the presentation" in recorded) and not ({"media asset", "ad copy"} & keys)
    if diffs:
        varied = [f"{k}: {v}" for k, v in diffs]
    else:
        varied = [rec_var]
    if presentation and windows_differ:
        varied = [v_ for v_ in varied if not v_.startswith("Use the")]
        varied.insert(
            0,
            "portion of the original video that played: "
            + "; ".join(f"{a} {fmt_ms(w[0])}–{fmt_ms(w[1])}" for a, w in win.items()),
        )
    elif presentation:
        varied.insert(0, "planned presentation change (not visible in copy, CTA or media file)")
    varied += [f"per the traffic handoff: {h}" for h in handoff]
    n_elems = len(diffs) + len(handoff) + (1 if presentation else 0)
    multi = re.search(r"in both (.+?) and (.+?)(?:\.|$)", recorded)
    if n_elems > 1 and not multi:
        parts_ = (
            (["the planned presentation change"] if presentation else []) + [k for k, _ in diffs] + handoff
        )
        verdict = f"The served ads and handoff show {n_elems} differences ({'; '.join(parts_)}), so the result compares full ads and cannot be credited to one element."
    elif len(diffs) == 1 and multi:
        verdict = (
            f"The {diffs[0][0]} is the only catalog difference, but it changed {multi.group(1)} and {multi.group(2)} together, "
            "so credit the whole asset, not one detail."
        )
    elif n_elems == 1 and len(diffs) == 1:
        verdict = f"Only the {diffs[0][0]} differs between the served ads, so the difference can be credited to that element."
    elif n_elems == 0:
        verdict = "The catalog shows the same ad in both arms, so the recorded design is the only difference."
    else:
        verdict = "The recorded design and the traffic handoff describe the change; the catalog alone cannot confirm which element moved the result."
    if dspend[a0] != dspend[a1]:
        verdict += f" Spend differs by arm (${dspend[a0]} versus ${dspend[a1]}), so compare cost per outcome rather than totals."
    la, lb = detect_lang(st.ads[adof[a0]]["ad_copy"]), detect_lang(st.ads[adof[a1]]["ad_copy"])
    if la != lb:
        sl = next((plan["scopes"][s]["language"] for s in dscope[a0] if s in plan["scopes"]), None)
        verdict += (
            f" Copy language differs ({la} versus {lb}); the audience language setting is {sl or 'unset'}, so the result speaks to that audience setting only,"
            " not to audiences with a different language setting."
        )
    if windows_differ:
        verdict += (
            " Playback windows (timestamps from the start of the original video): "
            + "; ".join(
                f"{a} played {fmt_ms(w[0])}–{fmt_ms(w[1])} ({w[2]} playbacks at start, {w[3]} CTA clicks)"
                for a, w in win.items()
            )
            + ". The arms showed different portions of the video, so credit the full cut, not a single element."
        )
    return {
        "status": "analyzed",
        "comparison_id": cid,
        "arms": arm_ids,
        "varied": varied,
        "held_fixed": fixed,
        "finding": "; ".join(parts) + ". " + verdict + f" Recorded design: {rec_var}.",
    }


# ---------------------------------------------------------------- creative + proposed test
def best_video_segment(plan, ad_id):
    st, req = plan["_st"], plan["req"]
    best = None
    for sid in plan["scopes"]:
        for d in st.get_deliveries(sid):
            if d["ad_id"] != ad_id or d["delivery_date"] > req["as_of"]:
                continue
            segs = sorted(
                st.video_segments(d["delivery_id"], req["as_of"]), key=lambda r: r["segment_start_ms"]
            )
            for s in segs:
                if s["playbacks_at_start"] <= 0 or s["cta_clicks"] is None:
                    continue
                rate = 100.0 * s["cta_clicks"] / s["playbacks_at_start"]
                plan.setdefault("segment_evidence", []).append(
                    {
                        "source_id": s["segment_report_id"],
                        "detail": f"{ad_id} on {d['delivery_id']} at {s['segment_start_ms']}–{s['segment_end_ms']} ms: {s['cta_clicks']} clicks from {s['playbacks_at_start']} playbacks",
                    }
                )
                if best is None or rate > best[0]:
                    best = (rate, s, segs[0], d["delivery_id"])
    return best


def first_sentence(txt):
    t = (txt or "").strip()
    m = re.split(r"(?<=[.!?])\s", t)
    return m[0][:200] if m else t[:200]


def creative_and_test(plan):
    st, req, T = plan["_st"], plan["req"], plan["T"]
    recs, comps, refs = [], [], []
    ap = plan.get("approval")
    if ap:
        for a in ap["approved"]:
            ad = st.ads[a]
            fs = first_sentence(ad["ad_copy"])
            slug = ad["media_path"].split("/")[-1]
            others = [x for x in ap["scores"] if x != a]
            recs.append(
                {
                    "ad_variant_id": a,
                    "element": "shipped creative (image and copy)",
                    "reference": fs,
                    "proposed_change": f"Keep {a} exactly as shipped (image {slug} and the line “{fs}”): the placement approval requires “{ap['phrase']}”, and it is the only eligible variant whose image file and copy match"
                    + (
                        f" ({', '.join(others)} {'does' if len(others) == 1 else 'do'} not)."
                        if others
                        else "."
                    ),
                    "reason": f"Match score {ap['scores'][a][0]} on image-file words {ap['scores'][a][1]} and copy words {ap['scores'][a][2]}.",
                    "source_id": a,
                }
            )
            refs.append(
                {
                    "source_id": a,
                    "detail": f"Approved creative: media {slug}, copy “{fs}”, CTA {ad['cta'] or 'none'}",
                }
            )
        for o in [x for x in ap["scores"] if x not in ap["approved"]]:
            refs.append(
                {
                    "source_id": o,
                    "detail": f"Not approved for this placement: media {st.ads[o]['media_path'].split('/')[-1]} does not match “{ap['phrase']}”",
                }
            )
    if not (T["wants_test"] or T["wants_creative"]):
        return recs, comps, refs
    cond = T.get("cond_test_ad")
    if cond:
        pls = [p for p in plan["P"] if p.ad_id == cond]
        zero = [p for p in pls if p.outcome_status == "confirmed" and p.outcomes == 0]
        if not zero:
            refs.append(
                {
                    "source_id": cond,
                    "detail": "Follow-up test not recommended: the cohort does not have a settled count of zero"
                    + (
                        " (outcome count still pending)"
                        if any(p.outcome_status != "confirmed" for p in pls)
                        else ""
                    ),
                }
            )
            return recs, comps, refs
        for p in zero:
            for rid, did, cnt in p.out_refs:
                refs.append(
                    {
                        "source_id": rid,
                        "detail": f"{cond} settled at {cnt} qualifying outcomes on {did}, which triggers the follow-up creative test",
                    }
                )
    base = plan["alloc"][0][0] if plan["alloc"] else None
    if cond:
        base = [p for p in plan["P"] if p.ad_id == cond][0]
    if base is None:
        cands = [p for p in plan["P"] if p.cpo is not None]
        base = min(cands, key=lambda p: p.cpo) if cands else None
    if base is None:
        return recs, comps, refs
    ad = st.ads[base.ad_id]
    is_video = ad["media_path"].endswith(".mp4")
    seg = best_video_segment(plan, base.ad_id) if is_video else None
    if seg:
        rate, s, s0, did = seg
        r0 = 100.0 * s0["cta_clicks"] / s0["playbacks_at_start"] if s0["playbacks_at_start"] else 0
        ref = f"{fmt_ms(s['segment_start_ms'])}–{fmt_ms(s['segment_end_ms'])}"
        recs.append(
            {
                "ad_variant_id": base.ad_id,
                "element": "video opening",
                "reference": ref,
                "proposed_change": f"Open the video on the scene that plays at {ref} instead of the current opening.",
                "reason": f"That segment drew {s['cta_clicks']} CTA clicks from {s['playbacks_at_start']} playbacks ({rnd(rate)} per 100), versus {rnd(r0)} per 100 in the first segment of {did}.",
                "source_id": s["segment_report_id"],
            }
        )
        refs.append(
            {
                "source_id": s["segment_report_id"],
                "detail": f"{s['cta_clicks']} CTA clicks from {s['playbacks_at_start']} playbacks at {ref}",
            }
        )
        varied, arms = "opening scene", ["Current opening", f"Opening from {ref} first"]
    else:
        fs = first_sentence(ad["ad_copy"])
        recs.append(
            {
                "ad_variant_id": base.ad_id,
                "element": "primary copy",
                "reference": fs,
                "proposed_change": "Test one clearer first line that names the qualifying action the client pays for, keeping the rest of the copy.",
                "reason": f"The current opening line is “{fs}”; the client's result depends on the qualifying outcome, which the line does not state.",
                "source_id": base.ad_id,
            }
        )
        refs.append({"source_id": base.ad_id, "detail": f"Ad copy: {fs}"})
        varied, arms = (
            "first line of copy",
            [f"Current {base.ad_id} copy", f"{base.ad_id} with the clearer first line"],
        )
    sec = req["secondary_metric"]
    prop = {
        "status": "proposed",
        "comparison_id": None,
        "arms": arms,
        "varied": [varied],
        "held_fixed": ["audience", "placement", "offer", "CTA", "dates", "spend per arm"],
        "decision_rule": f"Switch if cost per qualifying outcome falls and {label(sec)} stays {req['secondary_operator']} {req['secondary_limit_pct']}% once both arms settle. Otherwise keep the current version.",
    }
    prop.update(test_feasibility(plan))
    if T["wants_test"]:
        comps.append(prop)
    return recs, comps, refs


def test_feasibility(plan):
    st, req, T = plan["_st"], plan["req"], plan["T"]
    terms = {}
    for sid in plan["scopes"]:
        for L in st.limits(sid, req["as_of"]).values():
            t = parse_test_terms(L["reason"])
            if t.get("per_arm") is not None:
                terms = t
                break
        if terms:
            break
    out = {}
    per_arm, setup = T["test_media_per_arm"], T["test_setup_fee"] or 0.0
    if per_arm is None and terms:
        per_arm, setup = terms["per_arm"], terms.get("setup", 0.0)
    if per_arm is None:
        return out
    cost = 2 * per_arm + setup
    avail = float(plan["left"])
    out.update(
        {
            "estimated_cost_usd": rnd(cost),
            "available_for_test_usd": rnd(avail),
            "fits_budget": cost <= avail + 1e-9,
        }
    )
    if terms.get("people_per_arm") and terms.get("per_day") and terms.get("review_days") is not None:
        start = terms.get("start")
        if not start and terms.get("start_md"):
            start = date(int(req["as_of"][:4]), *terms["start_md"]).isoformat()
        start = start or req["as_of"]
        dd = math.ceil(terms["people_per_arm"] / terms["per_day"])
        res = result_date(start, dd, terms["review_days"])
        dl = T["deadline_text"] or req["decision_deadline"]
        out.update(
            {
                "sample_size_per_arm": terms["people_per_arm"],
                "delivery_days": dd,
                "review_days": terms["review_days"],
                "result_date": res,
                "start_date": start,
                "fits_deadline": res <= dl,
                "fits_available_sample": (
                    terms.get("available_per_arm") is None
                    or terms["people_per_arm"] <= terms["available_per_arm"]
                ),
            }
        )
    return out


def detect_lang(txt):
    t = txt or ""
    if re.search(r"[\u0C00-\u0C7F]", t):
        return "Telugu"
    if re.search(r"[\u0900-\u097F]", t):
        return "Hindi"
    if re.search(r"[\u0B80-\u0BFF]", t):
        return "Tamil"
    low = " " + t.lower() + " "
    if re.search(r"[¿¡ñ]|\b(prueba|el|la|para|tu|enlace|comparte|con|una)\b", low) and not re.search(
        r"\b(the|your|and|with)\b", low
    ):
        return "Spanish"
    return "English"


def language_comparison(plan):
    """Same scope, same date, equal spend, different copy language: compare, and check copy language vs audience language setting."""
    st, req = plan["_st"], plan["req"]
    q = req["question"]
    if not re.search(r"Telugu|Spanish|Hindi|Tamil|translation|language|English", q):
        return [], []
    for sid, sc in plan["scopes"].items():
        if not sc["eligible"]:
            continue
        by_ad = {}
        for p in plan["P"]:
            if p.scope_id == sid:
                by_ad[p.ad_id] = p
        langs = {a: detect_lang(st.ads[a]["ad_copy"]) for a in by_ad}
        if len(set(langs.values())) < 2:
            continue
        # pick the pair that differs in language only (same media + CTA), preferring the pair around the scope's language
        ads = sorted(by_ad)
        best = None
        for i, a in enumerate(ads):
            for b in ads[i + 1 :]:
                if langs[a] == langs[b]:
                    continue
                A, B = st.ads[a], st.ads[b]
                if A["media_path"] == B["media_path"] and (A["cta"] or "") == (B["cta"] or ""):
                    best = (a, b)
                    break
            if best:
                break
        if not best:
            continue
        a, b = best
        pa, pb = by_ad[a], by_ad[b]
        sl = sc.get("language") or ""
        aud_lang = (
            "Telugu"
            if sl.startswith("te")
            else "Spanish"
            if sl.startswith("es")
            else "Hindi"
            if sl.startswith("hi")
            else "Tamil"
            if sl.startswith("ta")
            else "English"
        )

        def desc(p, ad):
            cpo = f"${rnd(p.spend / p.outcomes)} per outcome" if p.outcomes else "cost per outcome pending"
            sec = (
                f"{label(req['secondary_metric'])} {rnd(p.sec_rate)}% ({p.sec_num} of {p.sec_den})"
                if p.sec_rate is not None
                else f"{label(req['secondary_metric'])} pending"
            )
            return f"{ad} ({langs[ad]} copy): spend ${rnd(p.spend)}, {p.outcomes} qualifying outcomes, {cpo}; {sec}"

        same_spend = abs(pa.spend - pb.spend) < 0.01
        finding = (
            f"Audience language setting in {sc['region']} is {sl or 'unset'} ({aud_lang}); "
            + desc(pa, a)
            + "; "
            + desc(pb, b)
            + ". "
            + (
                "Media, CTA, scope, delivery date and spend match, so ad-copy language is the only difference and the gap can be credited to the translation for this audience. "
                if same_spend and pa.deliveries[0]["delivery_date"] == pb.deliveries[0]["delivery_date"]
                else "Spend or dates differ, so credit the full ads rather than the translation alone. "
            )
            + "The result applies to this audience language setting only; it does not show how the copy performs for English-setting audiences."
        )
        comp = {
            "status": "analyzed",
            "comparison_id": None,
            "arms": [a, b],
            "varied": [f"language of the ad copy ({langs[a]} versus {langs[b]})"],
            "held_fixed": [
                "media asset",
                "CTA label",
                "audience language setting",
                "placement",
                "delivery date",
                "spend",
            ],
            "finding": finding,
        }
        ev = [
            {"source_id": a, "detail": f"{langs[a]} copy: {first_sentence(st.ads[a]['ad_copy'])[:90]}"},
            {"source_id": b, "detail": f"{langs[b]} copy: {first_sentence(st.ads[b]['ad_copy'])[:90]}"},
            {"source_id": sid, "detail": f"Audience language setting {sl or 'unset'} in {sc['region']}"},
        ]
        return [comp], ev
    return [], []
