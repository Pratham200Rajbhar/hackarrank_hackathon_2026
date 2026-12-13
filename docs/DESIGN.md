# Design notes
- **Campaign planning.** Gemini interprets the brief and can change the funding set. Python calculates amounts and enforces hard limits. Local CSV analysis remains available without sending data to Google.
- **Exact arithmetic.** Guardrail checks use `Fraction`; money uses `Decimal` with half-even cent rounding.
- **Unsettled is not safe.** Missing guardrail data excludes a placement.
- **Roadmap**: ad-platform connectors, response curves, incrementality inputs, multi-user auth, scheduled re-runs when pending data settles.
