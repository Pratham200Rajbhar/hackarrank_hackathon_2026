"""Deterministic parsing of request text (no LLM)."""

import re
from datetime import date, timedelta

MONTHS = {
    m: i
    for i, m in enumerate(
        [
            "January",
            "February",
            "March",
            "April",
            "May",
            "June",
            "July",
            "August",
            "September",
            "October",
            "November",
            "December",
        ],
        1,
    )
}


def money(s):
    return float(s.replace(",", ""))


def parse_request_text(req):
    q = req["question"]
    out = {}
    m = re.search(r"at least (\d+) confirmed outcomes", q)
    out["min_outcomes"] = int(m.group(1)) if m else None
    out["block_mode"] = "complete block" in q
    out["reservation_mode"] = "full-budget alternatives" in q
    # per-ad signed values: "$22 per qualifying unit for ad_09 and $25 for ad_11"
    vals = {}
    m = re.search(r"\$([\d.]+) per qualifying unit for (ad_\d+) and \$([\d.]+) for (ad_\d+)", q)
    if m:
        vals[m.group(2)] = float(m.group(1))
        vals[m.group(4)] = float(m.group(3))
    out["ad_values"] = vals
    # shared cap with dated revisions
    out["shared_ads"] = re.findall(r"shared cap covers (ad_\d+) and (ad_\d+) together", q)
    caps = [
        (d, money(v)) for d, v in re.findall(r"effective on (\d{4}-\d{2}-\d{2}) (?:was|is) \$([\d,.]+)", q)
    ]
    out["shared_caps"] = caps
    # test economics in request
    m = re.search(r"at least \$([\d.]+) of media per arm(?: plus a one-time \$([\d.]+) setup fee)?", q)
    out["test_media_per_arm"] = float(m.group(1)) if m else None
    out["test_setup_fee"] = float(m.group(2)) if m and m.group(2) else None
    m = re.search(r"delivery_(\d+) as the reference extract", q)
    out["reference_delivery"] = f"delivery_{m.group(1)}" if m else None
    m = re.search(
        r"by (January|February|March|April|May|June|July|August|September|October|November|December) (\d{1,2})",
        q,
    )
    out["deadline_text"] = None
    if m:
        y = int(req["as_of"][:4])
        out["deadline_text"] = date(y, MONTHS[m.group(1)], int(m.group(2))).isoformat()
    ql = q.lower()
    for junk in [
        "stress-test",
        "test-mode",
        "test mode",
        "test drive",
        "test link",
        "starter test",
        "starter-test",
        "assigned test",
        "test failure",
        "testing allowance",
        "tests and",
        "passing test",
        "test result",
        "test checkout",
        "test-drive",
        "unit test",
    ]:
        ql = ql.replace(junk, " ")
    verbs = r"(propose|design|draft|recommend|specify|sketch|suggest|write|plan|price|assess|run|try|test)"
    out["wants_test"] = bool(
        re.search(verbs + r"[^.?!]{0,90}\b(a/b|test|testable|comparison|experiment|follow-up)\b", ql)
        or re.search(r"\b(a/b test|follow-up|next test|test slot|test the|testable|experiment)\b", ql)
    )
    out["wants_creative"] = bool(
        out["wants_test"]
        or re.search(
            r"\b(suggest|propose|recommend|idea|brief|edit|wording|revise|change)\b[^.?!]{0,80}(creative|copy|opening|image|video|line|headline|sentence|cut|caption)|timestamp|image detail|line of copy|new creative|creative brief",
            ql,
        )
    )
    m = re.search(r"test for (ad_\d+) only if the current cohort has a settled count of zero", q)
    out["cond_test_ad"] = m.group(1) if m else None
    out["wants_peer"] = bool(out["reference_delivery"]) or "peer" in ql or "benchmark" in ql
    out["wants_video"] = bool(re.search(r"timestamp|video|clip|opening|segment", ql))
    return out


def parse_test_terms(reason):
    """Parse test-slot terms from a signed ad_limits reason."""
    t = {}
    m = re.search(r"\$([\d.]+) per arm", reason) or re.search(
        r"media (?:floor )?(?:is|of) \$([\d.]+)", reason
    )
    if m:
        t["per_arm"] = float(m.group(1))
    m = re.search(r"agreed media floor is \$([\d.]+) for each arm", reason)
    if m:
        t["per_arm"] = float(m.group(1))
    m = re.search(r"setup (?:fee )?(?:is )?\$([\d.]+)|readout setup is \$([\d.]+) once", reason)
    if m:
        t["setup"] = float(m.group(1) or m.group(2))
    if "no setup charge" in reason:
        t["setup"] = 0.0
    m = re.search(r"(\d+) (?:distinct|unique) eligible \w+ per arm", reason) or re.search(
        r"book (\d+) distinct eligible", reason
    )
    if m:
        t["people_per_arm"] = int(m.group(1))
    m = re.search(
        r"room to assign (\d+) per arm each day|(\d+) assigned per arm per day|assigned? (\d+) per arm per day",
        reason,
    )
    if m:
        t["per_day"] = int(m.group(1) or m.group(2) or m.group(3))
    m = re.search(r"(?:with )?(\d+) available per arm", reason)
    if m:
        t["available_per_arm"] = int(m.group(1))
    m = re.search(r"[Aa]llow (\w+) days? after delivery", reason)
    words = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7}
    if m:
        t["review_days"] = words.get(m.group(1).lower(), int(m.group(1)) if m.group(1).isdigit() else None)
    m = re.search(r"begins (\d{4}-\d{2}-\d{2})", reason)
    if m:
        t["start"] = m.group(1)
    m = re.search(
        r"test slot is (January|February|March|April|May|June|July|August|September|October|November|December) (\d{1,2})",
        reason,
    )
    if m:
        t["start_md"] = (MONTHS[m.group(1)], int(m.group(2)))
    return t


def result_date(start, delivery_days, review_days):
    d = date.fromisoformat(start) + timedelta(days=delivery_days + review_days)
    return d.isoformat()
