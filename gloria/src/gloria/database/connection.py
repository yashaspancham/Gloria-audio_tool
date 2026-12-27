"""Opens the database and creates its tables."""

import sqlite3
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path

TABLES = """
CREATE TABLE IF NOT EXISTS audio_group (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    created_at INTEGER NOT NULL
);
CREATE TABLE IF NOT EXISTS audio_file (
    id INTEGER PRIMARY KEY,
    group_id INTEGER NOT NULL REFERENCES audio_group (id) ON DELETE CASCADE,
    name TEXT NOT NULL,
    stored_name TEXT NOT NULL UNIQUE,
    duration_ms INTEGER NOT NULL,
    position INTEGER NOT NULL
);
CREATE INDEX IF NOT EXISTS files_in_group ON audio_file (group_id, position);
"""

_path: Path | None = None


def set_up_database(path: Path) -> None:
    """Call this once when the app starts."""
    global _path
    _path = path
    path.parent.mkdir(parents=True, exist_ok=True)
    with connect() as database:
        database.executescript(TABLES)


@contextmanager
def connect() -> Iterator[sqlite3.Connection]:
    """Save everything done inside the with block, or nothing if it fails."""
    database = sqlite3.connect(_path)
    try:
        database.row_factory = sqlite3.Row
        database.execute("PRAGMA foreign_keys = ON")
        with database:
            yield database
    finally:
        database.close()
