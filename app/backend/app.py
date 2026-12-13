"""FastAPI backend: cases, agent review, human decisions, export."""
import csv, io, json, os, sys, datetime
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "..", "code")); sys.path.insert(0, HERE)
from fastapi import FastAPI, HTTPException
from fastapi.responses import PlainTextResponse
from pydantic import BaseModel

D = os.path.join(HERE, "data")
app = FastAPI(title="Campaign Budget Agent")


def _load(name, default):
    p = os.path.join(D, name)
    return json.load(open(p)) if os.path.exists(p) else default


def _save(name, obj):
    os.makedirs(D, exist_ok=True); json.dump(obj, open(os.path.join(D, name), "w"))


def cases():
    if not os.path.exists(os.path.join(D, "cases.json")):
        import build; build.build()
    return _load("cases.json", [])


@app.get("/api/cases")
def list_cases():
    dec = _load("decisions.json", {}); rev = _load("reviews.json", {})
    return [{"case_id": c["case_id"], "campaign_id": c["campaign_id"], "budget_usd": c["budget_usd"], "objective": c["objective"],
             "mode": c["mode"], "confidence": c["confidence"], "funded": len(c["allocations"]), "unallocated": c["unallocated"],
             "flags": len(c["flags"]), "decision": dec.get(c["case_id"], {}).get("status", "pending"),
             "review": rev.get(c["case_id"], {}).get("verdict")} for c in cases()]


@app.get("/api/cases/{cid}")
def get_case(cid: str):
    c = next((x for x in cases() if x["case_id"] == cid), None)
    if not c: raise HTTPException(404, "case not found")
    return {**c, "decision": _load("decisions.json", {}).get(cid), "review": _load("reviews.json", {}).get(cid)}


@app.post("/api/cases/{cid}/review")
def run_review(cid: str):
    import review_all
    try: r = review_all.review_case(cid)
    except KeyError: raise HTTPException(404, "case not found")
    except Exception as e: raise HTTPException(502, f"agent review failed: {e}")
    rev = _load("reviews.json", {}); rev[cid] = r; _save("reviews.json", rev)
    return r


class Decision(BaseModel):
    status: str  # approved | rejected
    note: str = ""


@app.post("/api/cases/{cid}/decision")
def decide(cid: str, d: Decision):
    if d.status not in ("approved", "rejected", "pending"): raise HTTPException(422, "bad status")
    dec = _load("decisions.json", {})
    dec[cid] = {"status": d.status, "note": d.note, "at": datetime.datetime.utcnow().isoformat() + "Z"}
    _save("decisions.json", dec); return dec[cid]


@app.get("/api/stats")
def stats():
    cs = cases(); dec = _load("decisions.json", {}); rev = _load("reviews.json", {})
    cnt = lambda f: sum(1 for c in cs if f(c))
    return {"total": len(cs), "high": cnt(lambda c: c["confidence"] == "high"), "medium": cnt(lambda c: c["confidence"] == "medium"),
            "low": cnt(lambda c: c["confidence"] == "low"), "approved": sum(1 for v in dec.values() if v["status"] == "approved"),
            "rejected": sum(1 for v in dec.values() if v["status"] == "rejected"), "reviewed": len(rev),
            "agent_matches": sum(1 for v in rev.values() if v["verdict"] == "matches_engine"),
            "agent_rejected": sum(1 for v in rev.values() if v["verdict"] in ("rejected", "worse_than_engine")),
            "agent_better": sum(1 for v in rev.values() if v["verdict"] == "better_than_engine")}


@app.get("/api/decisions.csv", response_class=PlainTextResponse)
def export():
    dec = _load("decisions.json", {}); b = io.StringIO(); w = csv.writer(b, lineterminator="\n")
    w.writerow(["case_id", "status", "note", "decided_at"])
    for k, v in sorted(dec.items()): w.writerow([k, v["status"], v["note"], v["at"]])
    return b.getvalue()
