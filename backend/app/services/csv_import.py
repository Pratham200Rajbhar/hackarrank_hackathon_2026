"""CSV in. Friendly column names; blanks mean unknown."""

from __future__ import annotations

import csv
import io
from decimal import Decimal, InvalidOperation

from app.domain.models import Placement

COLUMNS = [
    "name",
    "group",
    "spend",
    "outcomes",
    "guardrail_bad",
    "guardrail_total",
    "max_spend",
    "group_cap",
    "eligible",
]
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
        if required:
            errs.append(f"row {line}: {field} is required")
        return None
    try:
        amount = Decimal(v)
        if not amount.is_finite() or amount.adjusted() > 15 or amount.as_tuple().exponent < -28:
            errs.append(f"row {line}: {field} is outside the supported numeric range")
            return None
        if amount < 0:
            errs.append(f"row {line}: {field} cannot be negative")
            return None
        if field in ("max_spend", "group_cap") and amount != amount.quantize(Decimal("0.01")):
            errs.append(f"row {line}: {field} must be a whole number of cents")
            return None
        return amount
    except InvalidOperation:
        errs.append(f"row {line}: {field} '{v}' is not a number")
        return None


def _int(v, field, line, errs):
    d = _dec(v, field, line, errs)
    if d is None:
        return None
    if d != d.to_integral_value() or d < 0:
        errs.append(f"row {line}: {field} must be a whole number, zero or more")
        return None
    return int(d)


def parse_placements_csv(text: str):
    """Returns (placements, errors). Never raises on bad content."""
    try:
        return _parse(text)
    except csv.Error as exc:
        return [], [f"Invalid CSV: {exc}"]


def _parse(text):
    errs, out = [], []
    rd = csv.DictReader(io.StringIO(text.lstrip("\ufeff"), newline=""), strict=True)
    if not rd.fieldnames:
        return [], ["the file is empty"]
    heads = [h.strip().lower() for h in rd.fieldnames]
    if len(set(heads)) != len(heads):
        return [], ["duplicate column names"]
    missing = [c for c in ("name", "spend", "outcomes") if c not in heads]
    if missing:
        return [], [f"missing column(s): {', '.join(missing)}. Expected: {', '.join(COLUMNS)}"]
    for i, raw in enumerate(rd, start=2):
        if None in raw:
            errs.append(f"row {i}: too many columns")
            continue
        r = {k.strip().lower(): v for k, v in raw.items() if k}
        if not any((v or "").strip() for v in r.values()):
            continue
        name = (r.get("name") or "").strip()
        if not name:
            errs.append(f"row {i}: name is required")
            continue
        spend = _dec(r.get("spend"), "spend", i, errs, required=True)
        flag = (r.get("eligible") or "").strip().lower()
        if flag not in ("", "yes", "true", "1", "y", "no", "false", "0", "n"):
            errs.append(f"row {i}: eligible must be yes or no")
            continue
        elig = flag in ("", "yes", "true", "1", "y")
        bad, tot = (
            _int(r.get("guardrail_bad"), "guardrail_bad", i, errs),
            _int(r.get("guardrail_total"), "guardrail_total", i, errs),
        )
        if (bad is None) != (tot is None):
            errs.append(f"row {i}: give both guardrail_bad and guardrail_total, or neither")
        if bad is not None and tot is not None and bad > tot:
            errs.append(f"row {i}: guardrail events exceed the base")
        out.append(
            Placement(
                name=name,
                group=(r.get("group") or "all").strip() or "all",
                spend=spend if spend is not None else Decimal(0),
                outcomes=_int(r.get("outcomes"), "outcomes", i, errs),
                guardrail_bad=bad,
                guardrail_total=tot,
                max_spend=_dec(r.get("max_spend"), "max_spend", i, errs),
                group_cap=_dec(r.get("group_cap"), "group_cap", i, errs),
                eligible=elig,
            )
        )
    if not out and not errs:
        errs.append("add at least one placement")
    return out, errs
