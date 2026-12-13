# Are the Campaigns Working? — campaign-budget agent + evaluator

## Running the agent

From the workspace root, `make setup` installs the dependencies. For a standalone copy, install `requirements.txt` with Python 3.12. Run from this directory with the dataset in `../dataset/` or set `ORCH_DATASET`. Use FFmpeg with JPEG encoding support for the visual planner.

```bash
python main.py
python evaluation/main.py
```

The first command reproduces the local baseline in `../output.csv`. It also writes traces and a usage report. The second evaluates that output. The offline sample regression uses the baseline in both modes.

### Gemini mode

Only when authorized to share campaign records and sampled media with Google, set `GEMINI_API_KEY` in the environment or the workspace's `backend/.env` and run `python main.py --gemini`. The same evaluator then checks this run. Both modes overwrite the same output paths. For a pilot, supply all four options `--requests`, `--out`, `--trace` and `--usage` to isolate its artifacts.

1. Read cutoff-filtered performance, limits and brief. Gemini selects additional placements to inspect. Mandatory signed creative checks also trigger inspection.
2. Decode images and sample eight frames per reported segment with FFmpeg. The model sees labeled contact sheets, not audio. Missing or short segments can limit accuracy.
3. Gemini cites requirements and marks individual placements as meeting, failing or uncertain. The allocator removes blocked candidates and recalculates the split using the signed objective. A separate request to the same model audits the proposed decision. Two correction rounds are allowed. Failure stops the run.
4. Python verifies IDs, requirement quotations, caps and budget. The output records creative observations, the proposed experiment and reasoning. The independent evaluator checks trace consistency and the submitted evidence. Neither model agreement nor a passing evaluator guarantees correct interpretation.

Gemini results can vary. The default model is `gemini-3.5-flash-lite`. The cost estimate uses standard rates of $0.30 per million input and $2.50 per million output tokens. The default $5 threshold checks estimated spending before each call and can overshoot by one call. Adjust `LLM_MAX_COST_USD` and `GEMINI_RPM` for the account. For development, `--cache-dir .ai-cache` caches structured replies on disk by input, media, task, model and schema. Keep caches private and omit this option from a final run so usage represents the whole submission. Use a fresh output directory when comparing modes and exclude all secrets and caches from submission.

## Offline baseline

```
request ─► evidence tools ─► metrics engine ─► decision (allocator / block / option solver) ─► writers ─► output.csv
              │ (logged)         exact math          rules from the request + ad_limits           │
              └──────────────── trace ───────────────────────────────────────────────────────────┴─► evaluator re-derives everything
```

* **Evidence tools** (`agent/data.py`, every call is logged to `hackathon/code/traces/run_traces.jsonl`): `get_brief`, `get_scopes`,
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
* **Evaluator** (`hackathon/code/evaluation/main.py`): independent of the agent's engine. For each case it checks Evidence (brief/scope read,
  every query on the `as_of` cutoff, every citation exists and is not post-cutoff, funded placements backed by reports), Reasoning
  (all reported metrics recomputed from raw SQLite, A/B arms and spend, test cost arithmetic, video timestamps and quoted copy) and
  Decision (budget reconciles, scope eligible, caps respected, secondary limit met on settled data, no compliant room left idle without
  a stated rule). It also regression-tests the agent on the 37 sample requests against `sample_output.csv`.
  Negative tests (tampered plans) are caught: overspend, wrong metric, post-cutoff citation, missing brief, ineligible scope.
