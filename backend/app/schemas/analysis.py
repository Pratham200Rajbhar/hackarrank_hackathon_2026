from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class SettingsIn(BaseModel):
    model_config = ConfigDict(allow_inf_nan=False)
    budget: float = Field(gt=0, multiple_of=0.01, le=1e15)
    objective: str = "cost_per_outcome"
    guardrail_op: str = "<="
    guardrail_pct: Optional[float] = Field(None, ge=0, le=100)
    guardrail_name: str = "guardrail rate"
    outcome_value: Optional[float] = None
    incentive_cost: float = 0
    min_sample: int = Field(30, ge=1)
    funding_group: Optional[str] = None


class AnalysisCreate(BaseModel):
    title: str = "Untitled analysis"
    csv: str
    use_gemini: bool = False
    brief: str = Field("", max_length=6000)
    creative_row: str = ""
    creative: str = Field("", max_length=5500000)
    settings: SettingsIn


class ValidateIn(BaseModel):
    csv: str = ""
