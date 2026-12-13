"""Case planner: evidence -> decision -> structured plan (deterministic core)."""

import math
import re
from fractions import Fraction

from .engine import build_placements, meets
from .parse import parse_request_text


def fmt_ms(ms):
    s = ms / 1000.0
    m, sec = divmod(s, 60)
    return (
        f"{int(m):02d}:{sec:04.1f}".replace(".0", "")
        if abs(sec - round(sec)) < 1e-9
        else f"{int(m):02d}:{sec:04.1f}"
    )


def sc_name(sc):
    return sc.get("region") or sc.get("country")


STOP = set(
    "the a an and or to of for use shipped creative wording visual copy video image version ad ads with that this".split()
)


def stem(w):
    return w[:5]


def toks(s):
    return [w for w in re.findall(r"[a-z0-9]+", s.lower().replace("’", "'")) if w not in STOP and len(w) > 2]


def match_score(req_phrase, ad):
    neg = {stem(w) for w in re.findall(r"\bno ([a-z]+)", req_phrase.lower())}
    req_phrase = re.sub(r"\bno [a-z]+", " ", req_phrase.lower())
    rt = {stem(w) for w in toks(req_phrase)}
    slug = ad["media_path"].split("/")[-1]
    slug = re.sub(r"-\d{6,}.*$", "", slug)
    st_ = {stem(w) for w in toks(slug.replace("-", " "))}
    cp = {stem(w) for w in toks(ad["ad_copy"] or "")}
    pen = 3 * len(neg & (st_ | cp))
    return 2 * len(rt & st_) + len(rt & cp) - pen, sorted(rt & st_), sorted(rt & cp)


class Planner:
    def __init__(self, store):
        self.st = store

    # ------------------------------------------------------------------
    def plan(self, req, excluded=None):
        st = self.st
        T = parse_request_text(req)
        budget = float(req["budget_usd"])
        obj = req["objective"]
        if "zero live-mode misroutes" in req["question"]:
            req = dict(req)
            req["_zero_metric"] = "live_mode_misrouting_rate"
        st.get_brief(req["campaign_id"])
        P = build_placements(st, req)
        if excluded:
            for p in P:
                if f"{p.ad_id}@{p.scope_id}" in excluded:
                    p.eligible_scope = False
        scopes = {s["scope_id"]: s for s in st.get_scopes(req["case_id"])}
        audit = None
        am = re.search(r"records (\d+) misroutes? among the (\d+) adjudicated", req["question"])
        if am:
            tot = int(re.search(r"fixed (\d+)-checkout cohort", req["question"]).group(1))
            adj = int(am.group(2))
            a_mis = int(am.group(1))
            unres = tot - adj
            lang = "Spanish" if "Spanish" in req["question"] else ""
            for p in P:
                sc_ = scopes[p.scope_id]
                if (
                    p.sec_status == "pending"
                    and p.eligible_scope
                    and (not lang or "es" in (sc_["language"] or ""))
                ):
                    worst = a_mis + unres
                    lim = float(req["secondary_limit_pct"])
                    p.sec_num, p.sec_den, p.sec_status = worst, tot, "partial_window"
                    audit = dict(
                        ad=p.ad_id,
                        scope=p.scope_id,
                        best=100.0 * a_mis / tot,
                        worst=100.0 * worst / tot,
                        adjudicated=adj,
                        unresolved=unres,
                        total=tot,
                        adj_mis=a_mis,
                        tolerate=max(0, math.floor(lim * tot / 100.0 + 1e-9) - a_mis),
                        passes=100.0 * worst / tot <= lim + 1e-9,
                    )
        value = float(req["outcome_value_usd"]) if req["outcome_value_usd"] else None
        incent = float(req["incentive_cost_usd"]) if req["incentive_cost_usd"] else 0.0
        trace = {"tools": ["get_scopes", "get_deliveries", "outcome_reports", "secondary_report", "limits"]}

        # shared cap across ads (dated)
        shared = None
        if T["shared_ads"] and T["shared_caps"]:
            valid = [c for c in T["shared_caps"] if c[0] <= req["as_of"]]
            if valid:
                shared = (set(T["shared_ads"][0]), max(valid)[1])

        # per-placement primary value
        def net_of(p):
            if p.outcomes is None:
                return None
            v = T["ad_values"].get(p.ad_id, value)
            if v is None:
                return None
            return p.outcomes * (v - incent) - p.spend

        mode = "rank"
        approval = None
        m = re.search(r"[Pp]lacement approval requires ([^.]*)\.", req["question"])
        if excluded is None and m and not (T["block_mode"] or T["reservation_mode"]):
            phrase = m.group(1)
            ads_here = sorted({p.ad_id for p in P if p.eligible_scope})
            sc = {a: match_score(phrase, st.ads[a]) for a in ads_here}
            top = max((v[0] for v in sc.values()), default=0)
            winners = [a for a, v in sc.items() if v[0] == top and top > 0]
            if winners and len(winners) < len(ads_here):
                approval = dict(phrase=phrase, approved=winners, scores={a: v for a, v in sc.items()})
        block_rows = []
        alloc, left = [], budget
        if "fixed booking options" in req["question"]:
            alloc, left, info = self.options_plan(req, P, scopes, budget)
            trace["options_info"] = info
            return dict(
                req=req,
                T=T,
                P=P,
                scopes=scopes,
                alloc=alloc,
                left=left,
                mode="options",
                trace=trace,
                net_of=net_of,
                shared=shared,
                value=value,
                incent=incent,
                block_rows=[],
                approval=None,
            )
        if T["block_mode"] or T["reservation_mode"]:
            mode = "block"
            alloc, left, info = self.block_plan(req, P, T, budget, obj, value, incent)
            trace["block_info"] = [
                (r["p"].ad_id, r["p"].scope_id, r["price"], r["proj"], r["net"]) for r in info
            ]
            block_rows = info
        else:
            cand = []
            for p in P:
                if not p.eligible_scope or p.cap <= 0:
                    continue
                if approval and p.ad_id not in approval["approved"]:
                    continue
                ok_sec = meets(p, req) is True or (
                    audit and p.ad_id == audit["ad"] and p.scope_id == audit["scope"] and audit["passes"]
                )
                if not ok_sec or p.zero_mis in ("fail", "pending"):
                    continue
                if not p.outcomes:
                    continue
                if T["min_outcomes"] and p.outcomes < T["min_outcomes"]:
                    continue
                if obj == "net_value":
                    n = net_of(p)
                    if n is None or n <= 0:
                        continue
                    key = (-(n / p.spend if p.spend else 0), p.ad_id)
                else:
                    key = (p.cpo, -p.outcomes, p.ad_id)
                cand.append((key, p))
            cand.sort(key=lambda x: x[0])
            ranked = [p for _, p in cand]
            alloc, left = self.fill(ranked, budget, shared)
        return dict(
            req=req,
            T=T,
            P=P,
            scopes=scopes,
            alloc=alloc,
            left=left,
            mode=mode,
            trace=trace,
            net_of=net_of,
            shared=shared,
            value=value,
            incent=incent,
            block_rows=block_rows,
            approval=approval,
            audit=audit,
        )

    # ------------------------------------------------------------------
    def fill(self, ranked, budget, shared):
        left = float(budget)
        scope_left, out = {}, []
        shared_total = [shared[1]] if shared else [0]
        for p in ranked:
            if left <= 1e-9:
                break
            sl = scope_left.setdefault(
                p.scope_id, p.scope_cap if p.scope_cap is not None else (1e18 if p.eligible_scope else 0.0)
            )
            room = min(left, sl, p.ad_cap if p.ad_cap is not None else 1e18)
            if shared and p.ad_id in shared[0]:
                room = min(room, shared_total[0])
            if room <= 1e-9:
                continue
            out.append((p, room))
            left -= room
            scope_left[p.scope_id] = sl - room
            if shared and p.ad_id in shared[0]:
                shared_total[0] -= room
        return out, left

    def block_plan(self, req, P, T, budget, obj, value, incent):
        """One indivisible signed block. price = signed ad limit; projection = floor(price/spend*outcomes)."""
        st, as_of = self.st, req["as_of"]
        rows = []
        for p in P:
            if not p.eligible_scope or p.ad_cap is None:
                continue
            price = p.ad_cap
            if p.outcomes is None or p.spend <= 0:
                continue
            proj = math.floor(Fraction(str(price)) / Fraction(str(p.spend)) * p.outcomes)
            lim = st.limits(p.scope_id, as_of).get(p.ad_id)
            contrib = None
            if lim:
                m = re.search(r"Contribution is \$([\d.]+)", lim["reason"])
                if m:
                    contrib = float(m.group(1))
            net = None
            if obj == "net_value" and contrib is not None:
                net = proj * (contrib - incent) - price
            ok = (
                meets(p, req) is True
                and price <= budget + 1e-9
                and (price <= (p.scope_cap if p.scope_cap is not None else 1e18) + 1e-9)
            )
            rows.append(dict(p=p, price=price, proj=proj, net=net, contrib=contrib, ok=ok))
        okrows = [r for r in rows if r["ok"]]
        if obj == "net_value":
            okrows = [r for r in okrows if r["net"] is not None and r["net"] > 0]
            okrows.sort(key=lambda r: (-r["net"], r["price"]))
        else:
            okrows = [r for r in okrows if r["proj"] > 0]
            okrows.sort(key=lambda r: (-r["proj"], r["price"]))
        if okrows:
            b = okrows[0]
            return [(b["p"], b["price"])], budget - b["price"], rows
        return [], budget, rows

    def options_plan(self, req, P, scopes, budget):
        """Fixed, non-prorated booking options listed in the request text (e.g. Starbucks rollout)."""
        q = req["question"]
        opts = []
        for m in re.finditer(
            r"([A-Z][\w\- ]*?): spend \$(\d+) on (ad_\d+) in ([A-Za-z ]+?) for (\d+) qualifying orders from (\d+) installs with (\d+) expected uninstalls?",
            q,
        ):
            opts.append(
                dict(
                    name=m.group(1).strip(),
                    parts=[
                        (
                            m.group(3),
                            m.group(4),
                            float(m.group(2)),
                            int(m.group(5)),
                            int(m.group(7)),
                            int(m.group(6)),
                        )
                    ],
                )
            )
        b = re.search(
            r"([A-Z][\w\- ]*?): spend \$(\d+) on (\w+) (ad_\d+) for (\d+) qualifying orders and \$(\d+) on (\w+) (ad_\d+) for (\d+)\. The bundle projects (\d+) uninstalls? from (\d+) \w+ installs and (\d+) from (\d+) \w+ installs",
            q,
        )
        if b:
            opts.append(
                dict(
                    name=b.group(1).strip(),
                    bundle=True,
                    parts=[
                        (
                            b.group(4),
                            b.group(3),
                            float(b.group(2)),
                            int(b.group(5)),
                            int(b.group(10)),
                            int(b.group(11)),
                        ),
                        (
                            b.group(8),
                            b.group(7),
                            float(b.group(6)),
                            int(b.group(9)),
                            int(b.group(12)),
                            int(b.group(13)),
                        ),
                    ],
                )
            )
        limit = float(req["secondary_limit_pct"])
        place = {}
        for p in P:
            place[(p.ad_id, sc_name(scopes[p.scope_id]))] = p

        def feasible(sel):
            spend, orders, un, ins = 0.0, 0, 0, 0
            per = {}
            for o in sel:
                for ad, city, sp, ordn, u, i in o["parts"]:
                    pl = place.get((ad, city))
                    if pl is None or not pl.eligible_scope:
                        return None
                    per[(ad, city)] = per.get((ad, city), 0.0) + sp
                    spend += sp
                    orders += ordn
                    un += u
                    ins += i
            for k, v in per.items():
                if v > place[k].cap + 1e-9:
                    return None
            if spend > budget + 1e-9 or ins == 0 or 100.0 * un / ins > limit + 1e-9:
                return None
            return dict(spend=spend, orders=orders, un=un, ins=ins, per=per)

        best, info = None, []
        n = len(opts)
        for mask in range(1, 1 << n):
            sel = [opts[i] for i in range(n) if mask >> i & 1]
            if any(o.get("bundle") for o in sel) and len(sel) > 1:
                continue  # bundle overlaps the standalone buys
            f = feasible(sel)
            info.append(([o["name"] for o in sel], f))
            if f and (best is None or (f["orders"], -f["spend"]) > (best[1]["orders"], -best[1]["spend"])):
                best = (sel, f)
        if not best:
            return [], budget, info
        alloc = [(place[k], v) for k, v in best[1]["per"].items()]
        return (
            alloc,
            budget - best[1]["spend"],
            dict(chosen=[o["name"] for o in best[0]], **best[1], options=info),
        )
