from __future__ import annotations

import json
import os
import sqlite3
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
from typing import Iterator


BASE_DIR = Path(__file__).resolve().parent.parent


def resolve_database_path() -> Path:
    configured_path = os.getenv("RESUME_MATCHER_DATABASE_PATH")
    if configured_path:
        return Path(configured_path)

    if os.getenv("VERCEL"):
        return Path("/tmp/resume_matcher.db")

    return BASE_DIR / "data" / "resume_matcher.db"


DATABASE_PATH = resolve_database_path()
DATA_DIR = DATABASE_PATH.parent


def initialize_database() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(DATABASE_PATH) as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS analyses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT NOT NULL,
                resume_text TEXT NOT NULL,
                job_description TEXT NOT NULL,
                match_score INTEGER NOT NULL,
                semantic_similarity REAL NOT NULL,
                matched_skills TEXT NOT NULL,
                missing_skills TEXT NOT NULL,
                suggestions TEXT NOT NULL
            )
            """
        )
        connection.commit()


@contextmanager
def get_connection() -> Iterator[sqlite3.Connection]:
    initialize_database()
    connection = sqlite3.connect(DATABASE_PATH)
    try:
        yield connection
        connection.commit()
    finally:
        connection.close()


def save_analysis(payload: dict[str, object], resume_text: str, job_description: str) -> datetime:
    created_at = datetime.now(timezone.utc)

    with get_connection() as connection:
        connection.execute(
            """
            INSERT INTO analyses (
                created_at,
                resume_text,
                job_description,
                match_score,
                semantic_similarity,
                matched_skills,
                missing_skills,
                suggestions
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                created_at.isoformat(),
                resume_text,
                job_description,
                int(payload["match_score"]),
                float(payload["semantic_similarity"]),
                json.dumps(payload["matched_skills"]),
                json.dumps(payload["missing_skills"]),
                json.dumps(payload["suggestions"]),
            ),
        )

    return created_at
