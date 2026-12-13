import os, sqlite3
from app.core.config import get_settings


def connect() -> sqlite3.Connection:
    path = os.environ.get("BUDGETAGENT_DB") or get_settings().db_path   # read each time so tests can redirect it
    os.makedirs(os.path.dirname(path), exist_ok=True)
    c = sqlite3.connect(path); c.row_factory = sqlite3.Row
    c.execute("create table if not exists analyses(id text primary key, created real, title text, csv text, settings text, plan text, review text, decision text)")
    return c
