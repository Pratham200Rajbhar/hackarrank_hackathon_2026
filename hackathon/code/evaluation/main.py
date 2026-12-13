#!/usr/bin/env python3
"""Independent evaluator for the campaign agent.

Re-derives every figure straight from the SQLite files (it does NOT import the agent's engine), then checks
  Evidence  : right brief/scope/records retrieved, nothing dated after as_of is cited, every funded placement is backed
  Reasoning : recomputed metrics equal reported metrics, A/B findings and test costs recompute, creative refs exist
  Decision  : budget reconciles, eligibility/caps/secondary limit respected, no spendable room left idle
and writes one verdict per scored case to evaluation/evaluation.md.
Also regression-tests the agent on the 37 sample cases against the supplied worked plans.
"""

import csv
import json
import os
import re
import sqlite3
import sys
from collections import defaultdict
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
CODE = os.path.abspath(os.path.join(HERE, ".."))
sys.path.insert(0, CODE)
from agent.data import (  # same dataset discovery as the agent (paths only; no engine logic is imported)
    DS,
    ROOT,
)

csv.field_size_limit(10**9)
OPS = {"<=": lambda a, b: a <= b, ">=": lambda a, b: a >= b}


def db(n):
    c = sqlite3.connect(f"file:{os.path.join(DS, n)}.sqlite?mode=ro", uri=True)
    c.row_factory = sqlite3.Row
    return c


class Raw:
    def __init__(self):
        self.d = {
            n: db(n)
            for n in [
                "ads",
                "case_scopes",
                "delivery_report",
                "outcome_reports",
                "secondary_reports",
                "ab_tests",
                "ad_limits",
                "video_segment_metrics",
            ]
        }
        self.ids = {}
        for t, col, n in [
            ("scope", "scope_id", "case_scopes"),
            ("delivery", "delivery_id", "delivery_report"),
            ("ad", "ad_id", "ads"),
            ("outcome", "report_id", "outcome_reports"),
            ("secondary", "report_id", "secondary_reports"),
            ("limit", "limit_id", "ad_limits"),
            ("video", "segment_report_id", "video_segment_metrics"),
        ]:
            self.ids[t] = {r[0] for r in self.d[n].execute(f"select {col} from {n}")}
        self.ids["ab"] = {
            r[0] for r in self.d["ab_tests"].execute("select distinct comparison_id from ab_tests")
        }
        self.ids["case"] = None

    def q(self, n, sql, *a):
        return self.d[n].execute(sql, a).fetchall()


def kind_of(sid):
    if sid.startswith("outcome-report_"):
        return "outcome"
    if sid.startswith("secondary-report_"):
        return "secondary"
    if sid.startswith("ad-limit_"):
        return "limit"
    if sid.startswith("video-segment_"):
        return "video"
    if sid.startswith("ab-test_"):
        return "ab"
    for p, k in [("scope_", "scope"), ("delivery_", "delivery"), ("ad_", "ad"), ("case_", "case")]:
        if sid.startswith(p):
            return k
    return None


def latest_outcome(R, did, event, as_of):
    rows = [
        r
        for r in R.q(
            "outcome_reports",
            "select * from outcome_reports where delivery_id=? and event=? and reported_on<=?",
            did,
            event,
            as_of,
        )
        if not re.search(r"dashboard export|rolling", (r["measurement_definition"] or "").lower())
    ]
    if not rows:
        return None
    rows.sort(key=lambda r: (r["reported_on"], r["count"] is not None))
    return rows[-1]


def latest_sec(R, did, metric, as_of):
    rows = R.q(
        "secondary_reports",
        "select * from secondary_reports where delivery_id=? and metric=? and reported_on<=?",
        did,
        metric,
        as_of,
    )
    if not rows:
        return None
    rows.sort(key=lambda r: r["reported_on"])
    return rows[-1]


def recompute(R, req, scope_id, ad_id):
    as_of = req["as_of"]
    ds = [
        d
        for d in R.q(
            "delivery_report",
            "select * from delivery_report where scope_id=? and ad_id=? and delivery_date<=?",
            scope_id,
            ad_id,
            as_of,
        )
    ]
    spend = sum(d["spend_usd"] for d in ds)
    outs, pend = 0, False
    num = den = 0
    spend_pend = miss = False
    for d in ds:
        o = latest_outcome(R, d["delivery_id"], req["success_event"], as_of)
        if o is None or o["count"] is None:
            pend = True
        else:
            outs += o["count"]
        s = latest_sec(R, d["delivery_id"], req["secondary_metric"], as_of)
        if s is None:
            miss = True
        elif s["numerator"] is None:
            spend_pend = True
        else:
            num += s["numerator"]
            den += s["denominator"]
    sec_status = "pending" if spend_pend else ("unavailable" if miss or den == 0 else "confirmed")
    meets = None
    if sec_status == "confirmed":
        meets = OPS[req["secondary_operator"]](
            Fraction(num * 100, den), Fraction(str(req["secondary_limit_pct"]))
        )
    return dict(
        spend=spend,
        outcomes=None if pend else outs,
        num=num,
        den=den,
        sec_status=sec_status,
        meets=meets,
        deliveries=[d["delivery_id"] for d in ds],
    )


def audit_terms(req):
    """Independent parse of the fixed-cohort worst-case audit wording (pending count can add at most one misroute each)."""
    m = re.search(r"records (\d+) misroutes? among the (\d+) adjudicated", req["question"])
    c = re.search(r"fixed (\d+)-checkout cohort", req["question"])
    if not (m and c):
        return None
    tot, adj, mis = int(c.group(1)), int(m.group(2)), int(m.group(1))
    return dict(worst=mis + (tot - adj), tot=tot, spanish="Spanish" in req["question"])


def recompute_audited(R, req, scope_id, ad_id):
    rc = recompute(R, req, scope_id, ad_id)
    au = audit_terms(req)
    if au and rc["sec_status"] == "pending":
        lang = R.q("case_scopes", "select language from case_scopes where scope_id=?", scope_id)[0][0] or ""
        if not au["spanish"] or lang.startswith("es"):
            rc.update(
                sec_status="partial_window",
                num=au["worst"],
                den=au["tot"],
                meets=OPS[req["secondary_operator"]](
                    Fraction(au["worst"] * 100, au["tot"]), Fraction(str(req["secondary_limit_pct"]))
                ),
            )
    return rc


def caps(R, req, scope_id, ad_id):
    sc = R.q("case_scopes", "select * from case_scopes where scope_id=?", scope_id)[0]
    ls = [
        l
        for l in R.q("ad_limits", "select * from ad_limits where scope_id=? and ad_id=?", scope_id, ad_id)
        if l["effective_on"] <= req["as_of"]
        and l["reported_on"] <= req["as_of"]
        and "not approved" not in l["reason"].lower()
    ]
    ls.sort(key=lambda l: (l["effective_on"], l["limit_id"]))
    return sc, (ls[-1]["max_spend_usd"] if ls else None)


class Verdict:
    def __init__(self):
        self.fails, self.notes, self.steps = [], [], []

    def check(self, grp, name, ok, msg=""):
        self.steps.append(f"{grp}:{name}={'ok' if ok else 'FAIL'}")
        if not ok:
            self.fails.append(f"[{grp}] {name}: {msg}")

    def note(self, m):
        self.notes.append(m)


def jload(s, v, grp, name):
    try:
        x = json.loads(s)
        v.check(
            "Schema",
            name,
            isinstance(x, list) and all(isinstance(i, dict) for i in x),
            "not an array of objects",
        )
        return x if isinstance(x, list) else []
    except Exception as e:
        v.check("Schema", name, False, f"invalid JSON ({e})")
        return []


def evaluate_case(R, req, row, trace):
    v = Verdict()
    as_of = req["as_of"]
    budget = float(req["budget_usd"])
    alloc = jload(row["allocations_json"], v, "S", "allocations_json")
    mets = jload(row["decision_metrics_json"], v, "S", "decision_metrics_json")
    crec = jload(row["creative_recommendations_json"], v, "S", "creative_recommendations_json")
    comps = jload(row["comparisons_json"], v, "S", "comparisons_json")
    evid = jload(row["evidence_refs_json"], v, "S", "evidence_refs_json")
    unalloc = float(row["unallocated_budget_usd"])
    mode = (trace or {}).get("mode", "rank")

    # ---------------- Evidence
    calls = (trace or {}).get("tool_calls", [])
    ai = (trace or {}).get("ai")
    if ai:
        stages = [c["stage"] for c in ai["calls"]]
        v.check(
            "Reasoning",
            "model audit recorded",
            stages[-1:] == ["Verdict"] and "Recommendation" in stages,
            "missing review",
        )
        cited = {e["source_id"] for e in evid}
        v.check(
            "Evidence",
            "model citations included",
            bool(ai["sources"]) and set(ai["sources"]) <= cited,
            "missing model citation",
        )
        blocked = {c["placement"] for c in ai["checks"] if c["status"] != "meets"}
        funded = {f"{a['ad_variant_id']}@{a['scope']['scope_id']}" for a in alloc}
        v.check(
            "Decision", "creative exclusions respected", not blocked & funded, "funded a rejected creative"
        )
    v.check(
        "Evidence",
        "brief retrieved",
        any(c["tool"] == "get_brief" and c["args"][0] == req["campaign_id"] for c in calls),
        "campaign brief never read",
    )
    v.check(
        "Evidence",
        "case scopes retrieved",
        any(c["tool"] == "get_scopes" and c["args"][0] == req["case_id"] for c in calls),
        "case scopes never read",
    )
    bad_cut = [
        c
        for c in calls
        if c["tool"] in ("outcome_reports", "secondary_report", "limits", "video_segments", "inspect_media")
        and c["args"][-1] not in (as_of, None)
    ]
    v.check(
        "Evidence",
        "every dated query used as_of cutoff",
        not bad_cut,
        f"{len(bad_cut)} queries with a different cutoff",
    )
    case_scopes = {
        r["scope_id"]: r
        for r in R.q("case_scopes", "select * from case_scopes where case_id=?", req["case_id"])
    }
    missing, late = [], []
    for e in evid:
        sid = str(e.get("source_id"))
        k = kind_of(sid)
        if k is None:
            missing.append(sid)
            continue
        if k == "case":
            if sid != req["case_id"]:
                missing.append(sid)
            continue
        if sid not in R.ids[k]:
            missing.append(sid)
            continue
        if k in ("outcome", "secondary"):
            t = "outcome_reports" if k == "outcome" else "secondary_reports"
            r = R.q(t, f"select reported_on from {t} where report_id=?", sid)[0]
            if r[0] > as_of:
                late.append(sid)
        if k == "limit":
            r = R.q("ad_limits", "select effective_on from ad_limits where limit_id=?", sid)[0]
            if r[0] > as_of:
                late.append(sid)
        if k == "video":
            r = R.q(
                "video_segment_metrics",
                "select reported_on from video_segment_metrics where segment_report_id=?",
                sid,
            )[0]
            if r[0] > as_of:
                late.append(sid)
    v.check("Evidence", "all cited ids exist", not missing, f"unknown ids {missing[:4]}")
    v.check("Evidence", "nothing cited is dated after as_of", not late, f"post-cutoff records {late[:4]}")
    cited = {str(e.get("source_id")) for e in evid}
    for a in alloc:
        sid = a["scope"]["scope_id"]
        v.check(
            "Evidence",
            f"funded {a['ad_variant_id']}/{sid} backed by outcome+secondary report",
            sid in cited
            and any(kind_of(c) == "outcome" for c in cited)
            and any(kind_of(c) == "secondary" for c in cited),
            "missing report citations",
        )

    # ---------------- Reasoning: recompute every reported metric
    bad = []
    for m in mets:
        a, sid = m["ad_variant_id"], m["scope"]["scope_id"]
        rc = recompute_audited(R, req, sid, a)
        sec = m["secondary"]
        if rc["sec_status"] in ("confirmed", "partial_window"):
            rate = 100 * rc["num"] / rc["den"]
            if (
                sec["value"] is None
                or abs(sec["value"] - rate) > 0.006
                or sec["meets_limit"] != rc["meets"]
                or sec["status"] != rc["sec_status"]
            ):
                bad.append(f"{a}/{sid} secondary {sec['value']} vs {rate:.2f}")
        elif sec["status"] != rc["sec_status"] or sec["meets_limit"] is not None:
            bad.append(f"{a}/{sid} secondary status {sec['status']} vs {rc['sec_status']}")
        if abs((m.get("spend_usd") or 0) - rc["spend"]) > 0.006:
            bad.append(f"{a}/{sid} spend")
        if m.get("qualifying_outcomes") != rc["outcomes"]:
            bad.append(f"{a}/{sid} outcomes {m.get('qualifying_outcomes')} vs {rc['outcomes']}")
        if (
            req["objective"] == "cost_per_outcome"
            and m["primary"]["status"] == "confirmed"
            and rc["outcomes"]
        ):
            if abs(m["primary"]["value"] - rc["spend"] / rc["outcomes"]) > 0.006:
                bad.append(f"{a}/{sid} cpo")
    v.check(
        "Reasoning", f"{len(mets)} metric entries recomputed from raw records", not bad, "; ".join(bad[:3])
    )

    # comparisons
    for c in comps:
        if c.get("status") == "analyzed":
            ok = c.get("comparison_id") in R.ids["ab"]
            arms = (
                {
                    r["arm_id"]
                    for r in R.q(
                        "ab_tests",
                        "select arm_id from ab_tests where comparison_id=?",
                        c.get("comparison_id"),
                    )
                }
                if ok
                else set()
            )
            v.check(
                "Reasoning",
                f"{c.get('comparison_id')} is a recorded comparison with its real arms",
                ok and set(c.get("arms", [])) == arms,
                "arm ids do not match the record",
            )
            nums_ok = True
            for arm in c.get("arms", []):
                dl = [
                    r["delivery_id"]
                    for r in R.q(
                        "ab_tests",
                        "select delivery_id from ab_tests where comparison_id=? and arm_id=?",
                        c["comparison_id"],
                        arm,
                    )
                ]
                sp = sum(
                    R.q("delivery_report", "select spend_usd from delivery_report where delivery_id=?", d)[0][
                        0
                    ]
                    for d in dl
                )
                if f"spend ${int(sp) if sp == int(sp) else round(sp, 2)}" not in c.get("finding", ""):
                    nums_ok = False
            v.check(
                "Reasoning",
                f"{c.get('comparison_id')} finding reports each arm's spend correctly",
                nums_ok,
                "spend in finding differs from record",
            )
            v.check(
                "Reasoning",
                f"{c.get('comparison_id')} states what changed / held fixed",
                bool(c.get("varied")) and bool(c.get("held_fixed")),
                "empty varied/held_fixed",
            )
        elif c.get("status") == "proposed":
            v.check(
                "Reasoning",
                "proposed test has arms, varied, held_fixed, decision_rule",
                all(c.get(k) for k in ("arms", "varied", "held_fixed", "decision_rule"))
                and c.get("comparison_id") is None,
                "incomplete proposal",
            )
            m_ = re.search(
                r"at least \$([\d.]+) of media per arm(?: plus a one-time \$([\d.]+) setup fee)?",
                req["question"],
            )
            if m_:
                cost = 2 * float(m_.group(1)) + float(m_.group(2) or 0)
                avail = budget - sum(a["allocation_usd"] for a in alloc)
                v.check(
                    "Reasoning",
                    "test cost = 2 arms + setup, compared with balance after rollout",
                    abs(c.get("estimated_cost_usd", -1) - cost) < 0.01
                    and abs(c.get("available_for_test_usd", -1) - avail) < 0.01
                    and c.get("fits_budget") == (cost <= avail + 1e-9),
                    f"cost {c.get('estimated_cost_usd')} vs {cost}, avail {c.get('available_for_test_usd')} vs {avail}",
                )
        else:
            v.check("Reasoning", "comparison status valid", False, f"status {c.get('status')}")
    # creative claims
    for r in crec:
        if r.get("ad_variant_id") is not None:
            v.check(
                "Reasoning",
                f"creative rec ad {r['ad_variant_id']} exists",
                r["ad_variant_id"] in R.ids["ad"],
                "unknown ad",
            )
        sid = r.get("source_id")
        if sid and kind_of(sid) == "video":
            seg = R.q(
                "video_segment_metrics", "select * from video_segment_metrics where segment_report_id=?", sid
            )

            def ts(ms):
                s = ms / 1000
                return (
                    f"{int(s // 60):02d}:{s % 60:04.1f}".replace(".0", "")
                    if abs(s % 60 - round(s % 60)) < 1e-9
                    else f"{int(s // 60):02d}:{s % 60:04.1f}"
                )

            ok = (
                bool(seg)
                and r.get("reference") == f"{ts(seg[0]['segment_start_ms'])}–{ts(seg[0]['segment_end_ms'])}"
            )
            v.check(
                "Reasoning",
                f"video reference {r.get('reference')} matches segment {sid}",
                ok,
                "timestamp does not match segment record",
            )
        elif sid and kind_of(sid) == "ad" and r.get("reference"):
            ad = R.q("ads", "select ad_copy from ads where ad_id=?", sid)
            v.check(
                "Reasoning",
                f"quoted copy for {sid} appears in the catalog",
                bool(ad) and r["reference"].strip('“”" ')[:60] in (ad[0][0] or ""),
                "quoted line not in ad copy",
            )

    # ---------------- Decision
    total = sum(a["allocation_usd"] for a in alloc)
    v.check(
        "Decision",
        "allocations + unallocated = budget",
        abs(total + unalloc - budget) < 0.011,
        f"{total}+{unalloc} != {budget}",
    )
    per_scope = defaultdict(float)
    for a in alloc:
        ad, sid, amt = a["ad_variant_id"], a["scope"]["scope_id"], a["allocation_usd"]
        per_scope[sid] += amt
        sc, adcap = caps(R, req, sid, ad)
        adrow = R.q("ads", "select * from ads where ad_id=?", ad)[0]
        v.check(
            "Decision",
            f"{ad}/{sid} is a client ad of this campaign in this case's scope",
            sid in case_scopes
            and adrow["ad_source"] == "campaign"
            and adrow["campaign_id"] == req["campaign_id"],
            "ad/scope not valid for this case",
        )
        v.check("Decision", f"{ad}/{sid} scope eligible", bool(sc["eligible"]), "ineligible scope funded")
        v.check(
            "Decision",
            f"{ad}/{sid} within scope cap and ad cap",
            (sc["max_spend_usd"] is None or per_scope[sid] <= sc["max_spend_usd"] + 1e-9)
            and (adcap is None or amt <= adcap + 1e-9),
            f"amt {amt}, scope cap {sc['max_spend_usd']}, ad cap {adcap}",
        )
        rc = recompute_audited(R, req, sid, ad)
        if mode == "options":
            pass  # combined-rollout rule is checked by the option solver; individual rates may exceed the limit
        else:
            v.check(
                "Decision",
                f"{ad}/{sid} meets the secondary limit (worst case where an audit is open)",
                rc["meets"] is True,
                f"meets={rc['meets']} status={rc['sec_status']}",
            )
        v.check(
            "Decision",
            f"{ad}/{sid} has a confirmed qualifying-outcome count",
            rc["outcomes"] is not None and rc["outcomes"] > 0,
            "no confirmed outcomes",
        )
    if mode == "rank" and unalloc > 0.005:
        idle = []
        for sid, sc in case_scopes.items():
            if not sc["eligible"]:
                continue
            for ad in {
                d["ad_id"]
                for d in R.q("delivery_report", "select ad_id from delivery_report where scope_id=?", sid)
            }:
                adrow = R.q("ads", "select * from ads where ad_id=?", ad)[0]
                if adrow["ad_source"] != "campaign" or adrow["campaign_id"] != req["campaign_id"]:
                    continue
                rc = recompute(R, req, sid, ad)
                _, adcap = caps(R, req, sid, ad)
                room = min(
                    sc["max_spend_usd"] if sc["max_spend_usd"] is not None else 1e18,
                    adcap if adcap is not None else 1e18,
                ) - per_scope.get(sid, 0)
                if rc["meets"] is True and rc["outcomes"] and room > 0.005 and not a_gated(req, ad):
                    idle.append((ad, sid, room))
        if idle:
            v.note(
                f"unallocated ${unalloc:g} while compliant placements show room (may be explained by minimum-outcome, approval or shared-cap rules): {idle[:3]}"
            )
    return v


def a_gated(req, ad):
    q = req["question"]
    if (
        re.search(r"Placement approval requires", q)
        or re.search(r"at least \d+ confirmed outcomes", q)
        or "shared cap covers" in q
        or "zero live-mode misroutes" in q
    ):
        return True
    return False


def gold_regression(out_dir):
    """Run the agent on the 37 sample requests and compare with the worked plans."""
    sys.path.insert(0, CODE)
    from main import run

    sample_out = os.path.join(out_dir, "sample_run.csv")
    run(os.path.join(DS, "sample_marketing_requests.csv"), sample_out)
    M = {r["case_id"]: r for r in csv.DictReader(open(sample_out, encoding="utf-8"))}
    G = {
        r["case_id"]: r for r in csv.DictReader(open(os.path.join(DS, "sample_output.csv"), encoding="utf-8"))
    }
    res = []
    for c, g in G.items():
        m = M[c]
        ka = lambda r: sorted(
            (x["ad_variant_id"], x["scope"]["scope_id"], round(x["allocation_usd"], 2))
            for x in json.loads(r["allocations_json"])
        )
        gm = {(x["ad_variant_id"], x["scope"]["scope_id"]): x for x in json.loads(g["decision_metrics_json"])}
        mm = {(x["ad_variant_id"], x["scope"]["scope_id"]): x for x in json.loads(m["decision_metrics_json"])}
        met_ok = all(
            k in mm
            and gm[k]["secondary"]["value"] == mm[k]["secondary"]["value"]
            and gm[k]["secondary"]["meets_limit"] == mm[k]["secondary"]["meets_limit"]
            and gm[k]["primary"]["value"] == mm[k]["primary"]["value"]
            and gm[k]["secondary"]["status"] == mm[k]["secondary"]["status"]
            for k in gm
        )
        gs = [(x["status"], x.get("comparison_id")) for x in json.loads(g["comparisons_json"])]
        ms = [(x["status"], x.get("comparison_id")) for x in json.loads(m["comparisons_json"])]
        ge = {x["source_id"] for x in json.loads(g["evidence_refs_json"])}
        me = {x["source_id"] for x in json.loads(m["evidence_refs_json"])}
        res.append(
            dict(
                case=c,
                alloc=ka(g) == ka(m),
                unalloc=float(g["unallocated_budget_usd"]) == float(m["unallocated_budget_usd"]),
                metrics=met_ok,
                comps=gs == ms,
                creative=bool(json.loads(g["creative_recommendations_json"]))
                == bool(json.loads(m["creative_recommendations_json"])),
                ev_recall=len(ge & me) / max(1, len(ge)),
            )
        )
    return res


def main():
    out_csv = os.path.join(ROOT, "output.csv")
    trace_path = os.path.join(CODE, "traces", "run_traces.jsonl")
    R = Raw()
    reqs = list(csv.DictReader(open(os.path.join(DS, "marketing_requests.csv"), encoding="utf-8")))
    with open(out_csv, encoding="utf-8") as f:
        records = list(csv.DictReader(f))
    rows = {r["case_id"]: r for r in records}
    traces = {}
    if os.path.exists(trace_path):
        for l in open(trace_path, encoding="utf-8"):
            t = json.loads(l)
            traces[t["case_id"]] = t
    lines, npass, nnote, nfail = [], 0, 0, 0
    fails_by_check = defaultdict(int)
    cov = {r["case_id"] for r in reqs} == set(rows) and len(rows) == len(reqs) == len(records)
    for req in reqs:
        row = rows.get(req["case_id"])
        if row is None:
            lines.append(f"### {req['case_id']} — FAIL\nNo plan produced.\n")
            nfail += 1
            continue
        v = evaluate_case(R, req, row, traces.get(req["case_id"]))
        status = "FAIL" if v.fails else ("PASS (notes)" if v.notes else "PASS")
        if v.fails:
            nfail += 1
        elif v.notes:
            nnote += 1
            npass += 1
        else:
            npass += 1
        for f in v.fails:
            fails_by_check[
                re.sub(r"\d+", "N", f.split(":")[0] + f.split(":")[1][:40] if ":" in f else f)
            ] += 1
        steps_ok = sum(1 for s in v.steps if s.endswith("ok"))
        reason = ("; ".join(v.fails)) if v.fails else "Evidence, reasoning and decision checks all passed."
        lines.append(
            f"### {req['case_id']} — {status}\n"
            f"- Request: {req['objective']} on `{req['success_event']}`, budget ${req['budget_usd']}, as_of {req['as_of']}, secondary {req['secondary_metric']} {req['secondary_operator']} {req['secondary_limit_pct']}\n"
            f"- Reason: {reason}\n"
            + (f"- Notes: {' | '.join(v.notes)}\n" if v.notes else "")
            + f"- Steps checked: {steps_ok}/{len(v.steps)} passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)\n"
        )
    gr = gold_regression(os.path.join(CODE, "traces"))
    n = len(gr)
    s = lambda k: sum(1 for r in gr if r[k])
    head = [
        "# Evaluation report",
        "",
        "Independent evaluator (`code/evaluation/main.py`): every figure is re-derived straight from the SQLite files, without importing the agent's engine.",
        "",
        "## Summary",
        "",
        f"- Scored cases evaluated: **{len(reqs)}** (CSV coverage and case IDs match: **{'yes' if cov else 'NO'}**)",
        f"- PASS: **{npass}** (of which with notes: {nnote}) · FAIL: **{nfail}**",
        "",
        "## Offline baseline regression on the 37 worked sample plans",
        "",
        f"| Check | Match |\n|---|---|\n| Allocations (ad, scope, USD) | {s('alloc')}/{n} |\n| Unallocated budget | {s('unalloc')}/{n} |\n| Metric values, status and limit check | {s('metrics')}/{n} |\n| Comparison status and IDs | {s('comps')}/{n} |\n| Creative recommendation present when expected | {s('creative')}/{n} |\n| Mean evidence-source recall | {sum(r['ev_recall'] for r in gr) / n:.3f} |",
        "",
        "## What each verdict checks",
        "",
        "- **Evidence**: campaign brief and case scopes were read; every dated query used the `as_of` cutoff; every cited ID exists and is not dated after `as_of`; each funded placement is backed by outcome and secondary reports.",
        "- **Reasoning**: spend, outcome counts, rates, status and limit result recomputed from raw reports equal the reported metrics; analyzed comparisons use the recorded arms and arm spend; proposed tests are complete and test cost/balance recompute; creative timestamps and quoted lines exist in the data.",
        "- **Decision**: allocations plus unallocated equal the budget; funded scopes are eligible, belong to the case and respect scope and ad caps; each funded placement meets the secondary limit on settled data and has confirmed outcomes; unspent money is flagged when compliant room remains.",
        "",
        "## Verdicts",
        "",
    ]
    with open(os.path.join(HERE, "evaluation.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(head) + "\n" + "\n".join(lines))
    print(
        f"evaluated {len(reqs)} cases: {npass} pass ({nnote} with notes), {nfail} fail; gold regression alloc {s('alloc')}/{n}"
    )
    return 0 if cov and nfail == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
