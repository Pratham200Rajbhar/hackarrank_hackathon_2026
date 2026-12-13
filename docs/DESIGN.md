# Design notes
- **Code decides, the model advises.** `backend/app/services/allocator.py` is the only place money is assigned. `services/agent.py` asks Gemini for its own split, then `verify()` re-checks budget, caps, eligibility and the guardrail. The model's plan is shown as a second opinion and never replaces the engine's.
- **Exact arithmetic.** Guardrail checks use `Fraction`; money uses `Decimal` with half-even cent rounding.
- **Unsettled is not safe.** Missing guardrail data excludes a placement.
- **Roadmap**: ad-platform connectors, response curves, incrementality inputs, multi-user auth, scheduled re-runs when pending data settles.
