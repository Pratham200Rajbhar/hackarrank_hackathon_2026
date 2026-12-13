# Are the Campaigns Working? — campaign-budget agent + evaluator

A deterministic, evidence-first agent that turns each marketing request into a funding plan (which ads, which
scopes, how many dollars), with metrics, creative/test recommendations, citations and a rationale. A separate,
independent evaluator audits every plan.

## Run it

```bash
# Python 3.10+ (tested on 3.13). No third-party packages are needed to run the agent or the evaluator.
python3 adapters/hackathon/main.py                 # writes ./output.csv (500 plans) + adapters/hackathon/traces/run_traces.jsonl + adapters/hackathon/evaluation/usage_report.md
python3 adapters/hackathon/evaluation/main.py      # writes adapters/hackathon/evaluation/evaluation.md (one verdict per case + 37-sample regression)
```

Both commands are run from the repository root and expect the kickoff inputs in `dataset/` (override with `ORCH_DATASET=/path`).
`pytest` is optional (see `requirements.txt`). Nothing needs an API key.

## How it works

```
request ─► evidence tools ─► metrics engine ─► decision (allocator / block / option solver) ─► writers ─► output.csv
              │ (logged)         exact math          rules from the request + ad_limits           │
              └──────────────── trace ───────────────────────────────────────────────────────────┴─► evaluator re-derives everything
```

* **Evidence tools** (`agent/data.py`, every call is logged to `adapters/hackathon/traces/run_traces.jsonl`): `get_brief`, `get_scopes`,
  `get_deliveries`, `outcome_reports`, `secondary_report`, `limits`, `video_segments`, `ab_for_delivery`, `ab_test`.
  All dated queries take `as_of`: a report counts only if `reported_on <= as_of`; a report with `count`/`numerator = NULL`
  and a later `settles_on` is **pending**; ad limits count only if `effective_on <= as_of` and are not marked "not approved";
  dashboard/rolling exports are not treated as qualifying outcomes.
* **Metrics engine** (`agent/engine.py`): joins delivery → outcome/secondary reports by delivery ID and pools deliveries per
  (ad, scope). Cost per outcome = spend / confirmed outcomes; rate = numerator / denominator checked with exact fractions
  (so `>= 94` is met at exactly 94%); rounding is half-even to match the worked plans. Net value = outcomes × (value − incentive) − spend.
* **Allocator** (`agent/plan.py`): keeps placements in eligible scopes whose secondary limit is *confirmed* as met and that have
  confirmed outcomes; ranks by the objective; fills each placement up to min(scope cap, ad-specific cap, remaining budget, shared cap),
  highest rank first; leaves everything else unallocated. Special rules parsed from the request: minimum confirmed outcomes,
  dated shared caps, signed indivisible blocks / full-budget reservations (projected outcomes = floor(price / historical spend × outcomes),
  net = projected × (contribution − incentive) − price), fixed booking options (combined-rollout limit), placement-approval creative match
  (image file name + copy tokens vs the requirement, with "no X" penalties), extra "zero live-mode misroute" checks, and fixed-cohort
  worst-case audits (best case, worst case, misroutes the option can still tolerate).
* **Comparisons** (`agent/writer.py`): a recorded comparison in `ab_tests` is reported as `analyzed` with each arm's spend, outcomes,
  cost per outcome and secondary result. The arms' *served* ads are diffed in the catalog (copy, CTA, media): if more than one element
  differs, or the recorded change covers several things (e.g. cup composition *and* flavor), the finding says the result is credited to
  the whole ad, not one element. Language arms report both the copy language and the audience language setting. Proposed tests
  (`status: proposed`) carry arms, what varies, what is held fixed and a decision rule, plus estimated cost, balance after rollout,
  `fits_budget`, and — when signed terms give delivery rates and review days — result date and `fits_deadline`.
* **Creative** : video ideas cite the segment with the highest CTA clicks per 100 playbacks (`video-segment_*`, timestamps measured from
  the start of the original video); copy ideas quote the exact opening line from the catalog; peer/reference extracts are assessed for
  comparability (goal, audience, placement, window, measurement definition) and used as idea sources, never as performance targets.
* **Evaluator** (`adapters/hackathon/evaluation/main.py`): independent of the agent's engine. For each case it checks Evidence (brief/scope read,
  every query on the `as_of` cutoff, every citation exists and is not post-cutoff, funded placements backed by reports), Reasoning
  (all reported metrics recomputed from raw SQLite, A/B arms and spend, test cost arithmetic, video timestamps and quoted copy) and
  Decision (budget reconciles, scope eligible, caps respected, secondary limit met on settled data, no compliant room left idle without
  a stated rule). It also regression-tests the agent on the 37 sample requests against `sample_output.csv`.
  Negative tests (tampered plans) are caught: overspend, wrong metric, post-cutoff citation, missing brief, ineligible scope.

## Reproducibility, models and cost

The submitted run makes **no model calls**: it is deterministic and byte-for-byte reproducible from the same inputs
(`usage_report.md` shows 0 calls, 0 tokens, $0). Creative understanding comes from catalog text, media file names and the
video-segment table; image/video pixels are not read. Limitations: wording of rationales and test designs is templated, so it is
precise but less fluent than a model-written plan, and copy edits are generic where the catalog alone cannot support a specific idea.
An optional model layer could polish the narrative; it would have to log every call through `agent/usage.py` and is not part of the scored run.

## Layout

```
adapters/hackathon/main.py                 entry point (agent run)
adapters/hackathon/agent/                  data.py (tools) engine.py (metrics) parse.py plan.py (decisions) writer.py assemble.py benchmark.py usage.py
adapters/hackathon/evaluation/main.py      independent evaluator   evaluation.md   usage_report.md
adapters/hackathon/traces/run_traces.jsonl one scored agent trace per case (tool calls, funded placements, special decisions)
```
