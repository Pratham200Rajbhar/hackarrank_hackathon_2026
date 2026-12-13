"""Risk analysis: what could make the plan wrong, in plain words."""

from __future__ import annotations

import math


def wilson(bad, total, z=1.96):
    if not total:
        return None
    p = bad / total
    d = 1 + z * z / total
    c = p + z * z / (2 * total)
    m = z * math.sqrt(p * (1 - p) / total + z * z / (4 * total * total))
    return 100 * (c - m) / d, 100 * (c + m) / d


def analyze(placements, plan, s):
    by = {(p.name, p.group): p for p in placements}
    flags = []
    for a in plan.allocations:
        p = by[(a["name"], a["group"])]
        lbl = f"{a['name']} ({a['group']})"
        if p.outcomes < s.min_sample:
            flags.append(
                {
                    "level": "warn",
                    "code": "thin_data",
                    "text": f"{lbl} is funded on only {p.outcomes} outcomes; its cost per outcome may not hold.",
                }
            )
        if p.spend > 0 and a["amount"] > float(p.spend) * s.scale_warn:
            flags.append(
                {
                    "level": "warn",
                    "code": "scaling",
                    "text": f"{lbl} gets ${a['amount']:.2f}, {a['amount'] / float(p.spend):.1f}x the ${float(p.spend):.2f} its history came from. Costs usually rise when you scale; start smaller or test.",
                }
            )
        if s.guardrail_pct is not None and p.guardrail_total:
            lo, hi = wilson(p.guardrail_bad, p.guardrail_total)
            lim = float(s.guardrail_pct)
            if lo <= lim <= hi:
                flags.append(
                    {
                        "level": "warn",
                        "code": "guardrail_uncertain",
                        "text": f"{lbl}: {s.guardrail_name} is {a['guardrail_rate_pct']}%, but with {p.guardrail_total} in the base the true rate could plausibly be {lo:.1f}% to {hi:.1f}%, which crosses the {lim:g}% limit.",
                    }
                )
    ranked = [a for a in plan.allocations]
    if len(ranked) > 1:
        tops = [a for a in ranked if abs(a["cost_per_outcome"] - ranked[0]["cost_per_outcome"]) < 1e-9]
        if len(tops) > 1 and s.objective != "net_value":
            flags.append(
                {
                    "level": "info",
                    "code": "tie",
                    "text": f"{len(tops)} placements tie on the best cost per outcome; ties go to higher volume, then name.",
                }
            )
    funded_cpo = [a["cost_per_outcome"] for a in plan.allocations]
    if funded_cpo:
        worst = max(funded_cpo)
        cheaper = []
        for e in plan.excluded:
            if "not settled" in e["reason"]:
                p = by.get((e["name"], e["group"]))
                if p and p.outcomes and p.spend > 0 and float(p.spend) / p.outcomes < worst:
                    cheaper.append(e["name"])
        if cheaper:
            flags.append(
                {
                    "level": "warn",
                    "code": "cheaper_unsettled",
                    "text": "Cheaper option(s) held back only because the guardrail is not settled: "
                    + ", ".join(sorted(set(cheaper)))
                    + ". Revisit when it settles.",
                }
            )
    if not plan.allocations:
        flags.append(
            {
                "level": "warn",
                "code": "nothing_funded",
                "text": "Nothing could be funded with the data provided. See the excluded list for why.",
            }
        )
    elif plan.unallocated > 0:
        flags.append(
            {
                "level": "info",
                "code": "unallocated",
                "text": f"${float(plan.unallocated):.2f} is left unallocated because caps or evidence do not allow more.",
            }
        )
    warns = len({f["code"] for f in flags if f["level"] == "warn"})  # count each kind of risk once
    return flags, ("low" if (warns >= 3 or not plan.allocations) else "medium" if warns >= 1 else "high")
