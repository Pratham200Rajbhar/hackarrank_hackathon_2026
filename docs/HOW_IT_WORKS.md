# How Budget Agent works

1. **Bring your data.** A CSV with one row per placement (ad, creative or channel in a market): spend, confirmed outcomes, a safety rate (bad events / base), optional caps and eligibility.
2. **Set the rules.** Budget, goal (lowest cost per outcome, most outcomes, highest net value) and an optional safety limit such as "refund rate at or below 5%".
3. **The engine builds the plan** (`backend/app/services/allocator.py`). It drops anything ineligible, unreported, unsettled or over the safety limit, ranks the rest by cost per outcome (or net value), and fills the budget cheapest-first while respecting each cap and each group's shared cap.
4. **The analyzer lists risks** (`analyzer.py`): thin data, scaling far past your history, safety rates that are statistically uncertain, ties, cheaper options held back by unsettled data. These set the confidence level.
5. **Campaign strategy** (`agent.py`). With explicit consent, Gemini interprets client restrictions and the attached image. Python simulates the strategy and checks budget, placement caps and eligibility. A separate Gemini request reviews the proposed plan before it is saved.
6. **View results.** Download a CSV, or adjust the settings and run another analysis. Previous results remain in local history.

## Screenshots
| | |
|---|---|
| ![empty](screenshots/1-home-empty.png) | ![new](screenshots/2-new-analysis.png) |
| ![plan](screenshots/3-plan-and-risks.png) | ![ai](screenshots/4-ai-check.png) |
| ![history](screenshots/5-history.png) | |
