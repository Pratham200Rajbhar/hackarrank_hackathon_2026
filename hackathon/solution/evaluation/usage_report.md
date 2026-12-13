# Token usage and cost report

Run: full scored dataset, 500 requests, generated 2026-12-13 08:01 UTC, wall time 0.2s.

## Model providers and models

**None.** The submitted `output.csv` was produced by the deterministic agent (SQLite evidence tools, exact-arithmetic metrics engine,
rule-based allocator, template writers). No language-model API was called during the run that produced it.

| Provider | Model | Calls | Input tokens | Output tokens | Est. cost (USD) |
|---|---|---:|---:|---:|---:|
| none | none | 0 | 0 | 0 | 0.00 |

## Totals

- Model calls: 0
- Input tokens: 0
- Output tokens: 0
- Total tokens: 0
- Average tokens per request (500 requests): 0.0
- Estimated total cost: $0.00
- Estimated cost per request: $0.0000

## Notes

- Cost is zero because decisions, metrics, citations and text are produced by code. This also makes the run fully reproducible: the same inputs give a byte-identical `output.csv`.
- Creative reading is done from the catalog (ad copy, CTA, media file name) and the video-segment table; no image or video pixels were sent to any model.
- If a model is later added for narrative polish, call `Usage.record(...)` per request so this report stays accurate.
