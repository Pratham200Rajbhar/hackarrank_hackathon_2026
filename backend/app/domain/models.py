from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal
from typing import Optional

OBJECTIVES = ("cost_per_outcome", "max_outcomes", "net_value")


@dataclass
class Placement:
    """One thing you can put budget into (an ad, creative or channel inside a market/group)."""

    name: str
    group: str = "all"  # budget caps can be shared inside a group (market, channel...)
    spend: Decimal = Decimal(0)  # historical spend that produced `outcomes`
    outcomes: Optional[int] = None  # confirmed outcomes; None = not reported yet
    guardrail_bad: Optional[int] = None  # e.g. refunds, uninstalls, late deliveries; None = unsettled
    guardrail_total: Optional[int] = None  # the base that rate is measured on
    max_spend: Optional[Decimal] = None  # cap for this placement; None = no cap
    group_cap: Optional[Decimal] = None  # cap shared by the whole group; None = no cap
    eligible: bool = True


@dataclass
class Settings:
    budget: Decimal
    objective: str = "cost_per_outcome"
    guardrail_op: str = "<="  # "<=" (rate must stay at or under) or ">=" (at or over)
    guardrail_pct: Optional[Decimal] = None  # None = no guardrail
    guardrail_name: str = "guardrail rate"
    outcome_value: Optional[Decimal] = None  # revenue per outcome (net_value objective)
    incentive_cost: Decimal = Decimal(0)  # cost per outcome (discounts, credits)
    min_sample: int = 30  # below this many outcomes a result is flagged as thin
    scale_warn: float = 3.0  # warn when funding > N x the spend the history came from
    funding_group: Optional[str] = None


@dataclass
class Plan:
    allocations: list = field(default_factory=list)
    unallocated: Decimal = Decimal(0)
    excluded: list = field(default_factory=list)
    flags: list = field(default_factory=list)
    confidence: str = "high"
    totals: dict = field(default_factory=dict)
    settings: dict = field(default_factory=dict)

    def to_dict(self):
        return {
            "allocations": self.allocations,
            "unallocated": float(self.unallocated),
            "excluded": self.excluded,
            "flags": self.flags,
            "confidence": self.confidence,
            "totals": self.totals,
            "settings": self.settings,
        }
