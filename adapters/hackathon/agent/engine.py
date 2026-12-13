"""Deterministic metrics + allocation engine (no LLM)."""
import math, re
from collections import defaultdict
from dataclasses import dataclass, field
from fractions import Fraction

OPS = {"<=": lambda a, b: a <= b, ">=": lambda a, b: a >= b, "<": lambda a, b: a < b, ">": lambda a, b: a > b}


def rnd(x, n=2):
    if x is None:
        return None
    from decimal import Decimal, ROUND_HALF_EVEN
    v = float(Decimal(repr(float(x))).quantize(Decimal(1).scaleb(-n), rounding=ROUND_HALF_EVEN))
    return int(v) if v == int(v) else v


@dataclass
class Placement:
    ad_id: str
    scope_id: str
    deliveries: list
    spend: float = 0.0
    impressions: int = 0
    clicks: int = 0
    outcomes: int | None = None          # None => pending/unavailable
    outcome_status: str = "confirmed"
    out_refs: list = field(default_factory=list)
    funnel: dict = field(default_factory=dict)
    sec_num: int | None = None
    sec_den: int | None = None
    sec_status: str = "unavailable"
    sec_refs: list = field(default_factory=list)
    sec_pending_settles: str | None = None
    scope_cap: float | None = None
    ad_cap: float | None = None
    remaining_capacity: int | None = None
    limit_ref: str | None = None
    eligible_scope: bool = True
    zero_mis: str = "na"   # live-mode misroute check: ok / fail / pending / na

    @property
    def cpo(self):
        if self.outcomes and self.outcomes > 0 and self.outcome_status == "confirmed":
            return self.spend / self.outcomes
        return None

    @property
    def sec_rate(self):
        if self.sec_num is not None and self.sec_den:
            return 100.0 * self.sec_num / self.sec_den
        return None

    @property
    def cap(self):
        c = self.scope_cap if self.scope_cap is not None else (1e18 if self.eligible_scope else 0.0)
        if self.ad_cap is not None:
            c = min(c, self.ad_cap)
        return c


def build_placements(store, req, case_id=None):
    case_id = case_id or req["case_id"]
    as_of = req["as_of"]
    ev = req["success_event"]
    metric = req["secondary_metric"]
    out = []
    for sc in store.get_scopes(case_id):
        lim = store.limits(sc["scope_id"], as_of)
        by_ad = defaultdict(list)
        for d in store.get_deliveries(sc["scope_id"]):
            ad = store.ads.get(d["ad_id"])
            if ad is None or ad["ad_source"] != "campaign" or ad["campaign_id"] != req["campaign_id"]:
                continue
            if d["delivery_date"] > as_of:
                continue
            by_ad[d["ad_id"]].append(d)
        for ad_id, ds in by_ad.items():
            p = Placement(ad_id, sc["scope_id"], ds)
            p.eligible_scope = bool(sc["eligible"])
            p.scope_cap = sc["max_spend_usd"]
            p.spend = sum(d["spend_usd"] for d in ds)
            p.impressions = sum(d["impressions"] for d in ds)
            p.clicks = sum(d["clicks"] for d in ds)
            L = lim.get(ad_id)
            if L:
                p.ad_cap = L["max_spend_usd"]
                p.remaining_capacity = L["remaining_capacity"]
                p.limit_ref = L["limit_id"]
            # outcomes
            tot, pend = 0, False
            for d in ds:
                reps = store.outcome_reports(d["delivery_id"], as_of)
                r = reps.get(ev)
                for k, v in reps.items():
                    if v["stage"] == "funnel" and v["count"] is not None:
                        p.funnel[k] = p.funnel.get(k, 0) + v["count"]
                if r is None or r["count"] is None:
                    pend = True
                else:
                    tot += r["count"]
                    p.out_refs.append((r["report_id"], d["delivery_id"], r["count"]))
            if pend:
                p.outcomes, p.outcome_status = (None, "pending") if not p.out_refs else (tot, "partial_window")
            else:
                p.outcomes = tot
            # secondary
            num, den, spend_pend, miss = 0, 0, False, False
            for d in ds:
                r = store.secondary_report(d["delivery_id"], metric, as_of)
                if r is None:
                    miss = True
                elif r["numerator"] is None:
                    spend_pend = True
                    p.sec_pending_settles = r["settles_on"]
                    p.sec_refs.append((r["report_id"], d["delivery_id"], None, r["denominator"]))
                else:
                    num += r["numerator"]; den += r["denominator"]
                    p.sec_refs.append((r["report_id"], d["delivery_id"], r["numerator"], r["denominator"]))
            if spend_pend:
                p.sec_status = "pending"
            elif miss:
                p.sec_status = "unavailable"
            elif den == 0:
                p.sec_status = "unavailable"
            else:
                p.sec_status, p.sec_num, p.sec_den = "confirmed", num, den
            if req.get("_zero_metric"):
                zs = []
                for d in ds:
                    r = store.secondary_report(d["delivery_id"], req["_zero_metric"], as_of)
                    zs.append("pending" if r is None or r["numerator"] is None else ("ok" if r["numerator"] == 0 else "fail"))
                p.zero_mis = "fail" if "fail" in zs else ("pending" if "pending" in zs or not zs else "ok")
            out.append(p)
    return out


def meets(p, req):
    """True / False / None for the secondary limit."""
    if p.sec_status != "confirmed" or p.sec_rate is None:
        return None
    return OPS[req["secondary_operator"]](Fraction(p.sec_num * 100, p.sec_den), Fraction(str(req["secondary_limit_pct"])))


def allocate(ranked, budget, caps_scope_total=None):
    """Greedy fill in rank order. Scope cap is shared across ads in the scope."""
    left = float(budget)
    scope_left = {}
    allocs = []
    for p in ranked:
        if left <= 1e-9:
            break
        sl = scope_left.setdefault(p.scope_id, p.scope_cap or 0.0)
        room = min(left, sl, p.ad_cap if p.ad_cap is not None else 1e18)
        if room <= 1e-9:
            continue
        allocs.append((p, room))
        left -= room
        scope_left[p.scope_id] = sl - room
    return allocs, left
