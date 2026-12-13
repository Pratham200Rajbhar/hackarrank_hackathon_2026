"""Token and standard paid tier cost accounting."""

import datetime


class Usage:
    PRICES = {"gemini-3.5-flash-lite": (0.30, 2.50)}

    def __init__(self):
        self.calls = []
        self.cache_hits = 0

    def record(self, provider, model, input_tokens, output_tokens):
        self.calls.append((provider, model, int(input_tokens), int(output_tokens)))

    def report(self, n_requests, runtime_s, out_path):
        by = {}
        for p, m, i, o in self.calls:
            d = by.setdefault((p, m), [0, 0, 0])
            d[0] += 1
            d[1] += i
            d[2] += o
        tin = sum(v[1] for v in by.values())
        tout = sum(v[2] for v in by.values())
        cost = 0.0
        lines = [
            "# Token usage and cost report",
            "",
            f"Run: campaign dataset, {n_requests} requests, generated {datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d %H:%M UTC')}, wall time {runtime_s:.1f}s.",
            "",
        ]
        if self.cache_hits:
            lines += [
                f"Development run with {self.cache_hits} cached responses. Totals cover new calls only. Rerun without cache for submission.",
                "",
            ]
        if not by and not self.cache_hits:
            lines += [
                "## Model providers and models",
                "",
                "**None.** The generated `output.csv` was produced by the deterministic agent (SQLite evidence tools, exact-arithmetic metrics engine,",
                "rule-based allocator, template writers). No language-model API was called during the run that produced it.",
                "",
                "| Provider | Model | Calls | Input tokens | Output tokens | Est. cost (USD) |",
                "|---|---|---:|---:|---:|---:|",
                "| none | none | 0 | 0 | 0 | 0.00 |",
                "",
            ]
        else:
            lines += [
                "## Per-model breakdown",
                "",
                "| Provider | Model | Calls | Input tokens | Output tokens | Est. cost (USD) |",
                "|---|---|---:|---:|---:|---:|",
            ]
            for (p, m), (c, i, o) in sorted(by.items()):
                pi, po = self.PRICES[m]
                k = (i * pi + o * po) / 1e6
                cost += k
                lines.append(f"| {p} | {m} | {c} | {i} | {o} | {k:.4f} |")
            lines.append("")
        total_calls = sum(v[0] for v in by.values())
        lines += [
            "## Totals",
            "",
            f"- Model calls: {total_calls}",
            f"- Input tokens: {tin}",
            f"- Output tokens: {tout}",
            f"- Total tokens: {tin + tout}",
            f"- Average tokens per request ({n_requests} requests): {(tin + tout) / max(1, n_requests):.1f}",
            f"- Estimated total cost: ${cost:.2f}",
            f"- Estimated cost per request: ${cost / max(1, n_requests):.4f}",
            "",
        ]
        if by:
            lines += [
                "Estimated standard paid rates per million tokens, including thinking output.",
                "https://ai.google.dev/gemini-api/docs/pricing",
            ]
        open(out_path, "w", encoding="utf-8").write("\n".join(lines))
