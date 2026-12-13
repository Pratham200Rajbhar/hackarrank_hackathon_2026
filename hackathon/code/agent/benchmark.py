"""Peer / reference-extract comparability assessment (deterministic)."""

from .writer import first_sentence, nice, rnd


def deliveries_of_ad(st, ad_id):
    return [d for v in st._deliv.values() for d in v if d["ad_id"] == ad_id]


def assess_delivery(plan, delivery_id):
    st, req = plan["_st"], plan["req"]
    d = st.deliv_by_id.get(delivery_id)
    if not d:
        return None
    sc = st.scope(d["scope_id"])
    ad = st.ads.get(d["ad_id"], {})
    client_scopes = [s for s in plan["scopes"].values() if s["eligible"]]
    aud = {s["audience"] for s in client_scopes}
    reasons, refs = [], []
    if sc["case_id"] is None:
        reasons.append("it ran in a peer market outside this client's approved scopes")
    elif sc["case_id"] != req["case_id"]:
        reasons.append("it belongs to a different case scope")
    elif not sc["eligible"]:
        reasons.append(
            f"its placement ({sc['region'] or sc['country']}, {sc['channel']}) is marked ineligible, so it cannot be booked or used as a booking benchmark"
        )
    if aud and sc["audience"] not in aud:
        reasons.append(f"its audience (“{sc['audience']}”) differs from the client's")
    if client_scopes and not any(
        sc["platform"] == s["platform"] and sc["channel"] == s["channel"] for s in client_scopes
    ):
        reasons.append("it ran on a different platform or placement")
    ad_src = ad.get("ad_source")
    if ad_src == "peer":
        reasons.append(f"it is a peer ad ({ad.get('brand')}) with its own offer and flight")
    cdates = [x["delivery_date"] for s in client_scopes for x in st.get_deliveries(s["scope_id"])]
    if cdates and (d["delivery_date"] < min(cdates) or d["delivery_date"] > max(cdates)):
        reasons.append(
            f"it ran on {nice(d['delivery_date'])}, outside the client's comparison window ({nice(min(cdates))}–{nice(max(cdates))})"
        )
    reps = st.outcome_reports(delivery_id, req["as_of"])
    ev = req["success_event"]
    if ev not in reps:
        others = sorted(k for k in reps)
        if others:
            defs = "; ".join(
                (reps[k]["measurement_definition"] or "").strip()
                for k in others
                if reps[k]["measurement_definition"]
            )
            reasons.append(
                f"it reports only {', '.join(o.replace('_', ' ') for o in others)} and no qualifying “{ev.replace('_', ' ')}” result"
                + (f" ({defs})" if defs else "")
            )
        else:
            reasons.append("it has no outcome report at the cutoff")
        for k in others:
            refs.append(
                (
                    reps[k]["report_id"],
                    f"{k.replace('_', ' ')}: {reps[k]['count']}"
                    + (
                        f" — {reps[k]['measurement_definition']}" if reps[k]["measurement_definition"] else ""
                    ),
                )
            )
    else:
        r = reps[ev]
        md = (r["measurement_definition"] or "").strip()
        if md and ("peer" in md.lower() or "exercise" in md.lower()):
            reasons.append(f"its measurement definition differs: {md}")
        refs.append((r["report_id"], f"{ev.replace('_', ' ')}: {r['count']}" + (f" — {md}" if md else "")))
    return dict(delivery=d, scope=sc, ad=ad, reasons=reasons, usable=not reasons, refs=refs)


def benchmark_notes(plan):
    """Returns (rationale_sentences, evidence_refs, creative_recs)."""
    st, req, T = plan["_st"], plan["req"], plan["T"]
    notes, ev, recs = [], [], []
    ref = T.get("reference_delivery")
    peer_ads = []
    if ref:
        a = assess_delivery(plan, ref)
        if a:
            d, sc = a["delivery"], a["scope"]
            cl = "not a usable benchmark" if not a["usable"] else "comparable"
            notes.append(
                f"The reference extract {ref} is {cl}: " + "; ".join(a["reasons"]) + "."
                if a["reasons"]
                else f"The reference extract {ref} matches the client's goal, audience and window."
            )
            ev.append(
                {
                    "source_id": ref,
                    "detail": f"Reference extract: {a['ad'].get('ad_id', d['ad_id'])} ran in {sc['region'] or sc['country']} on {nice(d['delivery_date'])}: ${rnd(d['spend_usd'])} spent, {d['impressions']:,} impressions, {d['clicks']} clicks. "
                    + ("Not comparable: " + "; ".join(a["reasons"]) if a["reasons"] else "Comparable"),
                }
            )
            for rid, det in a["refs"]:
                ev.append({"source_id": rid, "detail": f"Reference extract report — {det}"})
            if a["ad"].get("ad_source") == "peer":
                peer_ads.append(a["ad"])
    q = req["question"]
    if T["wants_peer"] and not peer_ads:
        for ad in st.ads.values():
            if ad["ad_source"] == "peer" and ad["campaign_id"] == req["campaign_id"]:
                brand = ad["brand"].lower().replace("’", "'")
                if brand.split()[0].strip("'") in q.lower().replace("’", "'"):
                    peer_ads.append(ad)
    seen = set()
    for ad in peer_ads:
        if ad["ad_id"] in seen:
            continue
        seen.add(ad["ad_id"])
        fs = first_sentence(ad["ad_copy"])
        ev.append(
            {
                "source_id": ad["ad_id"],
                "detail": f"{ad['brand']} peer creative: “{fs}” (CTA: {ad['cta'] or 'none'}; media {ad['media_path'].split('/')[-1]})",
            }
        )
        pds = deliveries_of_ad(st, ad["ad_id"])
        for pd in pds[:2]:
            ev.append(
                {
                    "source_id": pd["delivery_id"],
                    "detail": f"{ad['brand']} delivery on {nice(pd['delivery_date'])}: ${rnd(pd['spend_usd'])} spent, {pd['impressions']:,} impressions, {pd['clicks']} clicks; ran in a peer market with its own offer and flight, so use it as an idea source, not a performance benchmark",
                }
            )
            for k, r in st.outcome_reports(pd["delivery_id"], req["as_of"]).items():
                ev.append(
                    {
                        "source_id": r["report_id"],
                        "detail": f"{ad['brand']} {k.replace('_', ' ')}: {r['count']}"
                        + (f" ({r['measurement_definition']})" if r["measurement_definition"] else ""),
                    }
                )
        base = plan["alloc"][0][0].ad_id if plan["alloc"] else None
        recs.append(
            {
                "ad_variant_id": base,
                "element": "idea borrowed from peer creative",
                "reference": fs,
                "proposed_change": f"Test one idea from the {ad['brand']} creative (its line “{fs[:120]}”) on the client's own ad, keeping the client's offer, audience and price fixed.",
                "reason": "Peer results ran under another offer, audience and measurement window, so they inspire the test but do not set a target.",
                "source_id": ad["ad_id"],
            }
        )
        notes.append(
            f"The {ad['brand']} creative is an idea source only; its results are not a like-for-like benchmark."
        )
    return notes, ev, recs
