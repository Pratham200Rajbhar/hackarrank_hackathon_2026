"""All SQL for analyses lives here."""
import json, time, uuid
from typing import Optional
from app.db.session import connect


def insert(title: str, csv_text: str, settings: dict, plan: dict) -> str:
    aid = uuid.uuid4().hex[:10]
    with connect() as c:
        c.execute("insert into analyses values(?,?,?,?,?,?,?,?)", (aid, time.time(), title, csv_text, json.dumps(settings), json.dumps(plan), None, None))
    return aid


def get(aid: str) -> Optional[dict]:
    with connect() as c: r = c.execute("select * from analyses where id=?", (aid,)).fetchone()
    return _row(r) if r else None


def list_all() -> list:
    with connect() as c: return [_row(r) for r in c.execute("select * from analyses order by created desc")]


def delete(aid: str) -> None:
    with connect() as c: c.execute("delete from analyses where id=?", (aid,))


def set_review(aid: str, review: dict) -> None:
    with connect() as c: c.execute("update analyses set review=? where id=?", (json.dumps(review), aid))


def set_decision(aid: str, status: str, note: str) -> dict:
    v = {"status": status, "note": note, "at": time.time()}
    with connect() as c: c.execute("update analyses set decision=? where id=?", (json.dumps(v), aid))
    return v


def _row(r) -> dict:
    return {"id": r["id"], "created": r["created"], "title": r["title"], "csv": r["csv"], "settings": json.loads(r["settings"]),
            "plan": json.loads(r["plan"]), "review": json.loads(r["review"]) if r["review"] else None,
            "decision": json.loads(r["decision"]) if r["decision"] else None}
