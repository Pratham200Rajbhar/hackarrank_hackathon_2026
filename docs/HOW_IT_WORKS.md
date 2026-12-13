# How Budget Agent works

1. **Bring your data.** A CSV with one row per placement (ad, creative or channel in a market): spend, confirmed outcomes, a safety rate (bad events / base), optional caps and eligibility.
2. **Set the rules.** Budget, goal (lowest cost per outcome, most outcomes, highest net value) and an optional safety limit such as "refund rate at or below 5%".
3. **The engine builds the plan** (`backend/app/services/allocator.py`). It drops anything ineligible, unreported, unsettled or over the safety limit, ranks the rest by cost per outcome (or net value), and fills the budget cheapest-first while respecting each cap and each group's shared cap.
4. **The analyzer lists risks** (`analyzer.py`): thin data, scaling far past your history, safety rates that are statistically uncertain, ties, cheaper options held back by unsettled data. These set the confidence level.
5. **Optional AI check** (`agent.py`). Gemini proposes its own split; code re-verifies budget, caps, eligibility and the limit. The AI can disagree but never changes the plan. Numbers in its summary that are not in your data are flagged.
6. **You decide.** Approve or reject with a note, download the plan as CSV. Everything is saved locally in SQLite.

## Screenshots
| | |
|---|---|
| ![empty](screenshots/1-home-empty.png) | ![new](screenshots/2-new-analysis.png) |
| ![plan](screenshots/3-plan-and-risks.png) | ![ai](screenshots/4-ai-check.png) |
| ![history](screenshots/5-history.png) | |
