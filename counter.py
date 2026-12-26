"""Counts resume uploads. Stores only a number and timestamps, never resume content."""
import sqlite3
from contextlib import closing

DB = "uploads.db"


def _connect():
    db = sqlite3.connect(DB, timeout=10)
    db.execute("CREATE TABLE IF NOT EXISTS uploads "
               "(id INTEGER PRIMARY KEY, at TEXT DEFAULT CURRENT_TIMESTAMP)")
    return db


def add_upload():
    with closing(_connect()) as db, db:
        db.execute("INSERT INTO uploads DEFAULT VALUES")


def total_uploads():
    with closing(_connect()) as db:
        return db.execute("SELECT COUNT(*) FROM uploads").fetchone()[0]
