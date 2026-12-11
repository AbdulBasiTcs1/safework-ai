"""SQLite storage for SafeWork AI violation history."""

from __future__ import annotations

import sqlite3
from datetime import datetime, timezone
from pathlib import Path


class ViolationStore:
    def __init__(self, db_path: str = "data/safework.db"):
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._init_db()

    def _connect(self):
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn

    def _init_db(self):
        with self._connect() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS violations (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    created_at TEXT NOT NULL,
                    type TEXT NOT NULL,
                    label TEXT NOT NULL,
                    confidence REAL NOT NULL,
                    source TEXT NOT NULL,
                    evidence TEXT
                )
                """
            )

    def add(self, violation: dict, source: str, evidence: str | None = None) -> int:
        created_at = datetime.now(timezone.utc).isoformat()
        with self._connect() as conn:
            cursor = conn.execute(
                "INSERT INTO violations (created_at, type, label, confidence,"
                " source, evidence) VALUES (?, ?, ?, ?, ?, ?)",
                (created_at, violation["type"], violation["label"],
                 float(violation["confidence"]), source, evidence),
            )
            return int(cursor.lastrowid)

    def recent(self, limit: int = 50) -> list[dict]:
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT * FROM violations ORDER BY id DESC LIMIT ?", (limit,)
            ).fetchall()
            return [dict(row) for row in rows]

    def counts_by_type(self) -> dict:
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT type, COUNT(*) AS total FROM violations GROUP BY type"
            ).fetchall()
            return {row["type"]: row["total"] for row in rows}
