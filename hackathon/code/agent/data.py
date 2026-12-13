"""Evidence tools: every access is logged to a trace so the evaluator can audit retrieval."""

import csv
import os
import re
import sqlite3
from collections import defaultdict

csv.field_size_limit(10**9)
HERE = os.path.dirname(os.path.abspath(__file__))


def find_dataset():
    """ORCH_DATASET, else ./dataset, else a dataset/ next to or above the code folder."""
    cands = [
        os.environ.get("ORCH_DATASET"),
        os.path.join(os.getcwd(), "dataset"),
        os.path.join(HERE, "..", "..", "dataset"),
        os.path.join(HERE, "..", "dataset"),
        os.path.join(HERE, "..", "..", "..", "dataset"),
    ]
    for c in cands:
        if c and os.path.exists(os.path.join(c, "ads.sqlite")):
            return os.path.abspath(c)
    raise SystemExit("dataset/ not found: run from the repository root or set ORCH_DATASET")


DS = find_dataset()
ROOT = os.path.dirname(DS)


def _db(name):
    c = sqlite3.connect(f"file:{os.path.join(DS, name)}.sqlite?mode=ro", uri=True)
    c.row_factory = sqlite3.Row
    return c


TOOLS = [
    "get_brief",
    "get_scopes",
    "get_deliveries",
    "outcome_reports",
    "secondary_report",
    "limits",
    "video_segments",
    "ab_for_delivery",
    "ab_test",
]


class Store:
    def __getattribute__(self, name):
        attr = object.__getattribute__(self, name)
        if name in TOOLS and callable(attr):

            def traced(*a, **k):
                res = attr(*a, **k)
                try:
                    n = len(res)
                except TypeError:
                    n = 1 if res else 0
                object.__getattribute__(self, "calls").append({"tool": name, "args": [x for x in a], "n": n})
                return res

            return traced
        return attr

    def __init__(self):
        self.calls = []
        self.db = {
            n: _db(n)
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
        self.briefs = {}
        bd = os.path.join(DS, "campaign_briefs")
        for f in os.listdir(bd):
            t = open(os.path.join(bd, f), encoding="utf-8").read()
            m = re.search(r"Campaign ID\*\*\s*`(campaign_\d+)`", t)
            if m:
                self.briefs[m.group(1)] = t
        self.ads = {r["ad_id"]: dict(r) for r in self.db["ads"].execute("select * from ads")}
        self._deliv = defaultdict(list)
        for r in self.db["delivery_report"].execute("select * from delivery_report"):
            self._deliv[r["scope_id"]].append(dict(r))
        self.deliv_by_id = {d["delivery_id"]: d for v in self._deliv.values() for d in v}
        self._out = defaultdict(list)
        for r in self.db["outcome_reports"].execute("select * from outcome_reports"):
            self._out[r["delivery_id"]].append(dict(r))
        self._sec = defaultdict(list)
        for r in self.db["secondary_reports"].execute("select * from secondary_reports"):
            self._sec[r["delivery_id"]].append(dict(r))
        self._limits = defaultdict(list)
        for r in self.db["ad_limits"].execute("select * from ad_limits"):
            self._limits[r["scope_id"]].append(dict(r))
        self._scopes = {
            r["scope_id"]: dict(r) for r in self.db["case_scopes"].execute("select * from case_scopes")
        }
        self._case_scopes = defaultdict(list)
        for s in self._scopes.values():
            if s["case_id"]:
                self._case_scopes[s["case_id"]].append(s)
        self._vseg = defaultdict(list)
        for r in self.db["video_segment_metrics"].execute("select * from video_segment_metrics"):
            self._vseg[r["delivery_id"]].append(dict(r))
        self._ab = defaultdict(lambda: defaultdict(list))
        for r in self.db["ab_tests"].execute("select * from ab_tests"):
            self._ab[r["comparison_id"]][r["arm_id"]].append(dict(r))
        self._ab_by_delivery = defaultdict(set)
        for cid, arms in self._ab.items():
            for arm, rows in arms.items():
                for r in rows:
                    self._ab_by_delivery[r["delivery_id"]].add(cid)

    # ---- tools -------------------------------------------------------
    def get_brief(self, campaign_id):
        return self.briefs.get(campaign_id, "")

    def get_scopes(self, case_id):
        return list(self._case_scopes.get(case_id, []))

    def scope(self, scope_id):
        return self._scopes.get(scope_id)

    def get_deliveries(self, scope_id):
        return list(self._deliv.get(scope_id, []))

    def outcome_reports(self, delivery_id, as_of):
        """Latest report per event with reported_on <= as_of (cutoff-safe)."""
        best = {}
        for r in self._out.get(delivery_id, []):
            md = (r.get("measurement_definition") or "").lower()
            if r["reported_on"] <= as_of and "dashboard export" not in md and "rolling" not in md:
                k = r["event"]
                if (
                    k not in best
                    or r["reported_on"] > best[k]["reported_on"]
                    or (r["reported_on"] == best[k]["reported_on"] and r["count"] is not None)
                ):
                    best[k] = r
        return best

    def secondary_report(self, delivery_id, metric, as_of):
        best = None
        for r in self._sec.get(delivery_id, []):
            if r["metric"] == metric and r["reported_on"] <= as_of:
                if best is None or r["reported_on"] > best["reported_on"]:
                    best = r
        return best

    def limits(self, scope_id, as_of):
        """Latest limit per ad with effective_on <= as_of and reported_on <= as_of."""
        best = {}
        for r in self._limits.get(scope_id, []):
            if (
                r["effective_on"] <= as_of
                and r["reported_on"] <= as_of
                and "not approved" not in r["reason"].lower()
            ):
                k = r["ad_id"]
                if k not in best or (r["effective_on"], r["limit_id"]) > (
                    best[k]["effective_on"],
                    best[k]["limit_id"],
                ):
                    best[k] = r
        return best

    def video_segments(self, delivery_id, as_of=None):
        return [r for r in self._vseg.get(delivery_id, []) if as_of is None or r["reported_on"] <= as_of]

    def ab_for_delivery(self, delivery_id):
        return sorted(self._ab_by_delivery.get(delivery_id, []))

    def ab_test(self, comparison_id):
        return self._ab.get(comparison_id, {})
