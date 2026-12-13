"""Token/cost accounting. The decision core is deterministic, so a default run makes zero model calls.
If an optional LLM polish step is ever enabled, it must register every call here."""
import datetime


class Usage:
    PRICES = {"gemini-3.5-flash-lite": (0.10, 0.40)}  # ESTIMATE - verify against current Google pricing  # model -> (usd per 1M input tokens, usd per 1M output tokens)

    def __init__(self):
        self.calls = []

    def record(self, provider, model, input_tokens, output_tokens):
        self.calls.append((provider, model, int(input_tokens), int(output_tokens)))

    def report(self, n_requests, runtime_s, out_path):
        by = {}
        for p, m, i, o in self.calls:
            d = by.setdefault((p, m), [0, 0, 0]); d[0] += 1; d[1] += i; d[2] += o
        tin = sum(v[1] for v in by.values()); tout = sum(v[2] for v in by.values())
        cost = 0.0
        lines = ["# Token usage and cost report", "",
                 f"Run: full scored dataset, {n_requests} requests, generated {datetime.datetime.utcnow().strftime('%Y-%m-%d %H:%M UTC')}, wall time {runtime_s:.1f}s.", ""]
        if not by:
            lines += ["## Model providers and models", "",
                      "**None.** The submitted `output.csv` was produced by the deterministic agent (SQLite evidence tools, exact-arithmetic metrics engine,",
                      "rule-based allocator, template writers). No language-model API was called during the run that produced it.", "",
                      "| Provider | Model | Calls | Input tokens | Output tokens | Est. cost (USD) |", "|---|---|---:|---:|---:|---:|",
                      "| none | none | 0 | 0 | 0 | 0.00 |", ""]
        else:
            lines += ["## Per-model breakdown", "", "| Provider | Model | Calls | Input tokens | Output tokens | Est. cost (USD) |", "|---|---|---:|---:|---:|---:|"]
            for (p, m), (c, i, o) in sorted(by.items()):
                pi, po = self.PRICES.get(m, (0, 0)); k = (i * pi + o * po) / 1e6; cost += k
                lines.append(f"| {p} | {m} | {c} | {i} | {o} | {k:.4f} |")
            lines.append("")
        total_calls = sum(v[0] for v in by.values())
        lines += ["## Totals", "",
                  f"- Model calls: {total_calls}", f"- Input tokens: {tin}", f"- Output tokens: {tout}", f"- Total tokens: {tin + tout}",
                  f"- Average tokens per request ({n_requests} requests): {(tin + tout) / max(1, n_requests):.1f}",
                  f"- Estimated total cost: ${cost:.2f}", f"- Estimated cost per request: ${cost / max(1, n_requests):.4f}", ""]
        lines += ["## Notes", "",
                  "- Cost is zero because decisions, metrics, citations and text are produced by code. This also makes the run fully reproducible: the same inputs give a byte-identical `output.csv`.",
                  "- Creative reading is done from the catalog (ad copy, CTA, media file name) and the video-segment table; no image or video pixels were sent to any model.",
                  "- If a model is later added for narrative polish, call `Usage.record(...)` per request so this report stays accurate.", ""]
        open(out_path, "w", encoding="utf-8").write("\n".join(lines))
