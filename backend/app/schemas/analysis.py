from typing import Optional
from pydantic import BaseModel


class SettingsIn(BaseModel):
    budget: float
    objective: str = "cost_per_outcome"
    guardrail_op: str = "<="
    guardrail_pct: Optional[float] = None
    guardrail_name: str = "guardrail rate"
    outcome_value: Optional[float] = None
    incentive_cost: float = 0
    min_sample: int = 30


class AnalysisCreate(BaseModel):
    title: str = "Untitled analysis"
    csv: str
    settings: SettingsIn


class DecisionIn(BaseModel):
    status: str
    note: str = ""


class ValidateIn(BaseModel):
    csv: str = ""
