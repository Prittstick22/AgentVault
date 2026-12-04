"""Generic SQLite infrastructure; application schema is intentionally deferred."""
import os
import sqlite3
from contextlib import contextmanager
from pathlib import Path

@contextmanager
def connection(path=None):
    target = Path(path or os.getenv("DATABASE_PATH", "/storage/agentvault.sqlite3"))
    target.parent.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(target, timeout=5)
    try:
        db.row_factory = sqlite3.Row
        db.execute("PRAGMA foreign_keys = ON")
        with db:
            yield db
    finally:
        db.close()

def initialise_database(path=None):
    with connection(path) as db:
        db.execute("PRAGMA journal_mode = WAL").fetchone()
        db.execute("SELECT 1").fetchone()
