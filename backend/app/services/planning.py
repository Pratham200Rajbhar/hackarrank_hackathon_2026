"""Glue between request schemas and the allocator."""

from decimal import Decimal, InvalidOperation

from fastapi import HTTPException

from app.domain.models import Settings
from app.schemas.analysis import SettingsIn
from app.services.allocator import make_plan
from app.services.csv_import import parse_placements_csv


def _d(x):
    return None if x is None else Decimal(str(x))


def to_settings(s: SettingsIn) -> Settings:
    return Settings(
        budget=_d(s.budget),
        objective=s.objective,
        guardrail_op=s.guardrail_op,
        guardrail_pct=_d(s.guardrail_pct),
        guardrail_name=s.guardrail_name.strip() or "guardrail rate",
        outcome_value=_d(s.outcome_value),
        incentive_cost=_d(s.incentive_cost),
        min_sample=s.min_sample,
        funding_group=s.funding_group,
    )


def compute(csv_text: str, s: SettingsIn):
    ps, errs = parse_placements_csv(csv_text)
    if errs:
        raise HTTPException(422, {"errors": errs})
    try:
        return ps, make_plan(ps, to_settings(s))
    except ValueError as e:
        raise HTTPException(422, {"errors": str(e).split("; ")})
    except InvalidOperation:
        raise HTTPException(422, {"errors": ["a number could not be read"]})
