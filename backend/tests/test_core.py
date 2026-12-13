from decimal import Decimal as D

import pytest
from app.domain.models import Placement, Settings
from app.services.agent import verify
from app.services.allocator import make_plan
from app.services.csv_import import SAMPLE_CSV, parse_placements_csv


def P(name, spend, outs, bad=None, tot=None, **k):
    return Placement(name=name, spend=D(spend), outcomes=outs, guardrail_bad=bad, guardrail_total=tot, **k)


S = lambda **k: Settings(budget=D(k.pop("budget", 100)), **k)


def test_cheapest_first_and_caps():
    plan = make_plan([P("a", 100, 10, max_spend=D(60)), P("b", 100, 5)], S())
    assert [(x["name"], x["amount"]) for x in plan.allocations] == [("a", 60.0), ("b", 40.0)]
    assert plan.unallocated == 0


def test_never_exceeds_budget_or_caps():
    plan = make_plan(
        [P("a", 10, 10, group="g", group_cap=D(30)), P("b", 10, 5, group="g"), P("c", 10, 1)], S(budget=80)
    )
    assert sum(x["amount"] for x in plan.allocations) <= 80
    assert sum(x["amount"] for x in plan.allocations if x["group"] == "g") <= 30


def test_guardrail_exact_boundary_and_unsettled():
    ok = make_plan([P("a", 10, 10, 1, 10)], S(guardrail_pct=D(10)))  # exactly 10% passes <=
    assert ok.allocations
    bad = make_plan([P("a", 10, 10, 11, 100)], S(guardrail_pct=D(10)))
    assert not bad.allocations and "limit" in bad.excluded[0]["reason"]
    pend = make_plan([P("a", 10, 10)], S(guardrail_pct=D(10)))
    assert not pend.allocations and "settled" in pend.excluded[0]["reason"]
    ge = make_plan([P("a", 10, 10, 10, 100)], S(guardrail_pct=D(10), guardrail_op=">="))
    assert ge.allocations


def test_pending_outcomes_and_ineligible_excluded():
    plan = make_plan([P("a", 10, None), P("b", 10, 5, eligible=False), P("c", 10, 5)], S())
    assert [x["name"] for x in plan.allocations] == ["c"]
    assert {e["name"] for e in plan.excluded} == {"a", "b"}


def test_net_value_skips_losers():
    plan = make_plan([P("win", 100, 20), P("lose", 100, 5)], S(objective="net_value", outcome_value=D(10)))
    assert [x["name"] for x in plan.allocations] == ["win"]
    assert plan.totals["expected_net_value"] > 0


def test_flags_scaling_and_thin_data():
    plan = make_plan([P("a", 10, 5)], S(budget=100))
    codes = {f["code"] for f in plan.flags}
    assert {"thin_data", "scaling"} <= codes and plan.confidence != "high"


def test_validation_errors():
    with pytest.raises(ValueError):
        make_plan([], S())
    with pytest.raises(ValueError):
        make_plan([P("a", 1, 1)], S(budget=0))
    with pytest.raises(ValueError):
        make_plan([P("a", 1, 1), P("a", 1, 1)], S())


def test_csv_parsing_reports_errors_not_crashes():
    ps, e = parse_placements_csv(SAMPLE_CSV)
    assert not e and len(ps) == 6
    _, e = parse_placements_csv("name,spend\nx,5\n")
    assert "missing column" in e[0]
    _, e = parse_placements_csv("name,spend,outcomes\nx,abc,3\n")
    assert "not a number" in e[0]
    _, e = parse_placements_csv("name,spend,outcomes,guardrail_bad\nx,5,3,1\n")
    assert "both" in e[0]


def test_verify_rejects_cheating():
    ps = [P("a", 10, 5, max_spend=D(40)), P("b", 10, 5, eligible=False)]
    s = S(budget=100)
    assert verify(ps, s, [{"name": "a", "group": "all", "amount": 40}])[0]
    assert not verify(ps, s, [{"name": "a", "group": "all", "amount": 50}])[0]
    assert not verify(ps, s, [{"name": "b", "group": "all", "amount": 10}])[0]
    assert not verify(ps, s, [{"name": "zzz", "group": "all", "amount": 10}])[0]
    assert not verify(
        ps, s, [{"name": "a", "group": "all", "amount": 40}, {"name": "a", "group": "all", "amount": 1}]
    )[0]


def test_randomized_plan_invariants():
    import random

    rng = random.Random(20261213)
    for _ in range(300):
        settings = S(
            budget=D(rng.randrange(1, 100000)) / 100,
            guardrail_pct=D(5),
            objective=rng.choice(["cost_per_outcome", "max_outcomes", "net_value"]),
            outcome_value=D(30),
        )
        placements = [
            P(
                str(i),
                rng.randint(1, 500),
                rng.randint(0, 100),
                rng.randint(0, 10),
                100,
                group=str(i % 3),
                group_cap=D(rng.randrange(100000)) / 100,
                max_spend=D(rng.randrange(50000)) / 100,
                eligible=rng.random() > 0.15,
            )
            for i in range(12)
        ]
        plan = make_plan(placements, settings)
        assert verify(placements, settings, plan.allocations)[0]
        assert plan.unallocated >= 0
        assert sum(D(str(a["amount"])) for a in plan.allocations) + plan.unallocated == settings.budget
