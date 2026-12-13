"""CSV in. Friendly column names; blanks mean unknown."""
from __future__ import annotations
import csv, io
from decimal import Decimal, InvalidOperation
from app.domain.models import Placement

COLUMNS = ["name", "group", "spend", "outcomes", "guardrail_bad", "guardrail_total", "max_spend", "group_cap", "eligible"]
TEMPLATE_CSV = ",".join(COLUMNS) + "\n"
SAMPLE_CSV = """name,group,spend,outcomes,guardrail_bad,guardrail_total,max_spend,group_cap,eligible
Spring promo video,US,1200,150,9,300,800,1000,yes
Spring promo static,US,900,60,2,120,500,1000,yes
Spring promo video,UK,700,35,3,70,600,,yes
Brand search,US,1500,100,4,250,400,1000,yes
Retargeting banner,UK,400,50,,,300,,yes
Influencer clip,DE,500,20,1,40,300,,no
"""


def _dec(v, field, line, errs, required=False):
    v = (v or "").strip().replace("$", "").replace(",", "")
    if v == "":
        if required: errs.append(f"row {line}: {field} is required")
        return None
    try: return Decimal(v)
    except InvalidOperation:
        errs.append(f"row {line}: {field} '{v}' is not a number"); return None


def _int(v, field, line, errs):
    d = _dec(v, field, line, errs)
    if d is None: return None
    if d != d.to_integral_value() or d < 0:
        errs.append(f"row {line}: {field} must be a whole number, zero or more"); return None
    return int(d)


def parse_placements_csv(text: str):
    """Returns (placements, errors). Never raises on bad content."""
    errs, out = [], []
    rd = csv.DictReader(io.StringIO(text.lstrip("﻿")))
    if not rd.fieldnames: return [], ["the file is empty"]
    heads = [h.strip().lower() for h in rd.fieldnames]
    missing = [c for c in ("name", "spend", "outcomes") if c not in heads]
    if missing: return [], [f"missing column(s): {', '.join(missing)}. Expected: {', '.join(COLUMNS)}"]
    for i, raw in enumerate(rd, start=2):
        r = {k.strip().lower(): v for k, v in raw.items() if k}
        if not any((v or "").strip() for v in r.values()): continue
        name = (r.get("name") or "").strip()
        if not name: errs.append(f"row {i}: name is required"); continue
        spend = _dec(r.get("spend"), "spend", i, errs, required=True)
        elig = (r.get("eligible") or "yes").strip().lower() not in ("no", "false", "0", "n")
        bad, tot = _int(r.get("guardrail_bad"), "guardrail_bad", i, errs), _int(r.get("guardrail_total"), "guardrail_total", i, errs)
        if (bad is None) != (tot is None): errs.append(f"row {i}: give both guardrail_bad and guardrail_total, or neither")
        if spend is not None and spend < 0: errs.append(f"row {i}: spend cannot be negative")
        out.append(Placement(name=name, group=(r.get("group") or "all").strip() or "all", spend=spend if spend is not None else Decimal(0),
                             outcomes=_int(r.get("outcomes"), "outcomes", i, errs), guardrail_bad=bad, guardrail_total=tot,
                             max_spend=_dec(r.get("max_spend"), "max_spend", i, errs), group_cap=_dec(r.get("group_cap"), "group_cap", i, errs), eligible=elig))
    return out, errs
