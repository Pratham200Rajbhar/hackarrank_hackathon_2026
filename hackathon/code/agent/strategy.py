"""Gather only in-scope creative evidence and simulate verified campaign choices."""

import json
import re
import subprocess
from functools import lru_cache
from pathlib import Path

from campaign_ai import Inspection, decide
from google.genai import types

from .assemble import build_row
from .data import DS


@lru_cache(maxsize=128)
def extract(path, start, end):
    # Sample inside the interval, never across a cut to the next delivered window.
    cmd = ["ffmpeg", "-nostdin", "-v", "error"]
    if start is not None:
        cmd += ["-ss", str(start / 1000)]
    cmd += ["-i", str(path)]
    vf = "scale=512:-2"
    if start is not None:
        step = max(1, (end - start) / 8)
        vf = f"trim=duration={(end - start) / 1000},fps={1000 / step},scale=256:-2,tile=4x2"
    return subprocess.check_output(
        cmd + ["-vf", vf, "-frames:v", "1", "-f", "image2pipe", "-vcodec", "mjpeg", "-"], timeout=25
    )


def inspect(st, item, key, cutoff):
    asset = item["ad"]["media_path"]
    if not asset:
        return [], []
    path = (Path(DS) / asset).resolve()
    if not path.is_relative_to(Path(DS).resolve()) or not path.is_file():
        raise ValueError("Invalid campaign asset")
    windows = [(None, None, item["ad"]["ad_id"])]
    if path.suffix.lower() == ".mp4":
        windows = []
        for delivery in item["deliveries"]:
            segments = st.video_segments(delivery, cutoff)
            for seg in segments:
                windows.append((seg["segment_start_ms"], seg["segment_end_ms"], seg["segment_report_id"]))
    media, refs = [], []
    for start, end, source in windows:
        label = f"{key} {source}"
        if start is not None:
            label += f" [{start}, {end}) ms in original video, chronological frames left to right"
        data = extract(path, start, end)
        if not data:
            raise ValueError("No frames decoded for " + label)
        media.extend([label, types.Part.from_bytes(data=data, mime_type="image/jpeg")])
        refs.append({"source_id": source, "detail": label})
    st.calls.append({"tool": "inspect_media", "args": [key, cutoff], "n": len(refs)})
    return media, refs


def recommend(ai, planner, base):
    st, req = planner.st, base["req"]
    start = len(ai.calls)
    brief = st.get_brief(req["campaign_id"])
    baseline = build_row(base, st)
    items, required = {}, []
    for p in base["P"]:
        if not p.eligible_scope:
            continue
        key = f"{p.ad_id}@{p.scope_id}"
        rule = st.limits(p.scope_id, req["as_of"]).get(p.ad_id, {}).get("reason", "")
        items[key] = dict(
            ad=st.ads[p.ad_id],
            scope=base["scopes"][p.scope_id],
            deliveries=[d["delivery_id"] for d in p.deliveries],
            rules=[req["question"], rule, brief],
        )
        if re.search(
            "placement approval requires|footage that actually played|approved package",
            rule + req["question"],
            re.I,
        ):
            required.append(key)
    task = """Read the request and latest limits. Extract decision requirements and
select placement IDs for inspect_image or inspect_video when the actual creative could affect approval,
comparison or a creative edit. Use exact ad@scope keys. Do not request irrelevant assets."""
    for _ in range(3):
        inspection = ai.ask(Inspection, task, {"request": req, "placements": items, "brief": brief})
        if set(inspection.inspect) <= items.keys():
            break
        task += " Correct invalid IDs. Allowed placements: " + ", ".join(items)
    media, refs = [], json.loads(baseline["evidence_refs_json"])
    selected = set(inspection.inspect) | set(required)
    if selected - items.keys():
        raise RuntimeError("Model requested an unknown placement.")
    for key in sorted(selected):
        parts, sources = inspect(st, items[key], key, req["as_of"])
        media.extend(parts)
        refs.extend(sources)
    context = dict(
        request=req,
        requirements=inspection.requirements,
        placements=items,
        required_checks=required,
        sources=sorted({r["source_id"] for r in refs}),
        metrics=json.loads(baseline["decision_metrics_json"]),
        comparisons=json.loads(baseline["comparisons_json"]),
        strategies={"objective": "Optimize under signed requirements and approved creative only."},
    )

    def simulate(strategy, excluded):
        plan = planner.plan(req, excluded)
        total = sum(a for _, a in plan["alloc"])
        if abs(total + plan["left"] - float(req["budget_usd"])) > 0.005 or plan["left"] < -0.005:
            raise ValueError("Budget does not reconcile")
        for p, amount in plan["alloc"]:
            if not p.eligible_scope or amount <= 0 or amount > p.cap + 0.005:
                raise ValueError("Ineligible allocation")
        return plan, {"funded": [(p.ad_id, p.scope_id, a) for p, a in plan["alloc"]], "left": plan["left"]}

    plan, report = decide(ai, context, simulate, media)
    row = build_row(plan, st)
    evidence = json.loads(row["evidence_refs_json"])
    ids = {r["source_id"] for r in evidence}
    for ref in refs:
        if ref["source_id"] not in ids and (
            ref["source_id"] in report["sources"] or ref["source_id"].startswith("video-segment")
        ):
            evidence.append(ref)
            ids.add(ref["source_id"])
    row["evidence_refs_json"] = json.dumps(evidence, ensure_ascii=False)
    notes = [report["explanation"]] + [
        f"{x['placement']} ({x['status']}): {x['observation']}" for x in report["checks"]
    ]
    recs = json.loads(row["creative_recommendations_json"])
    comps = json.loads(row["comparisons_json"])
    if recs and (base["T"]["wants_test"] or base["T"]["wants_creative"]):
        edit = report["next_test"]
        proposed = [c for c in comps if c["status"] == "proposed"]
        if proposed:
            for c in proposed:
                c.update(
                    arms=["Current creative", edit],
                    varied=["Single creative edit described in the challenger"],
                )
            row["comparisons_json"] = json.dumps(comps, ensure_ascii=False)
        for rec in recs:
            if rec.get("element") in ("primary copy", "video opening"):
                rec.update(proposed_change=edit, element="Controlled creative test")
        row["creative_recommendations_json"] = json.dumps(recs, ensure_ascii=False)
        notes.append("Next test: " + edit)
    row["rationale"] += " " + " ".join(notes)
    report.update(calls=ai.calls[start:], inspected=sorted(selected), requirements=inspection.requirements)
    return plan, row, report
