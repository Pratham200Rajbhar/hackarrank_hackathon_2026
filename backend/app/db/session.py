import os
import sqlite3
from contextlib import closing, contextmanager

from app.core.config import get_settings


@contextmanager
def connect():
    path = (
        os.environ.get("BUDGETAGENT_DB") or get_settings().db_path
    )  # read each time so tests can redirect it
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with closing(sqlite3.connect(path)) as c, c:
        c.row_factory = sqlite3.Row
        c.execute(
            "create table if not exists analyses(id text primary key, created real, title text, csv text, settings text, plan text)"
        )
        yield c
