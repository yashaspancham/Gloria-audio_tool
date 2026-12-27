"""Saves and reads files."""

import sqlite3

from gloria.database.connection import connect
from gloria.database.models import AudioFile, NewFile


def files_in_group(group_id: int) -> list[AudioFile]:
    with connect() as database:
        rows = database.execute(
            "SELECT id, group_id, name, stored_name, duration_ms FROM audio_file"
            " WHERE group_id = ? ORDER BY position",
            (group_id,),
        )
        return [AudioFile(**row) for row in rows]


def all_stored_names() -> set[str]:
    with connect() as database:
        rows = database.execute("SELECT stored_name FROM audio_file")
        return {row["stored_name"] for row in rows}


def add_files(group_id: int, files: list[NewFile]) -> None:
    """Add files to the end of a group."""
    with connect() as database:
        insert_files(database, group_id, files)


def insert_files(
    database: sqlite3.Connection, group_id: int, files: list[NewFile]
) -> None:
    first = database.execute(
        "SELECT COALESCE(MAX(position) + 1, 0) FROM audio_file WHERE group_id = ?",
        (group_id,),
    ).fetchone()[0]
    database.executemany(
        "INSERT INTO audio_file (group_id, name, stored_name, duration_ms, position)"
        " VALUES (?, ?, ?, ?, ?)",
        [
            (group_id, file.name, file.stored_name, file.duration_ms, position)
            for position, file in enumerate(files, start=first)
        ],
    )


def rename_file(file_id: int, name: str) -> None:
    with connect() as database:
        database.execute("UPDATE audio_file SET name = ? WHERE id = ?", (name, file_id))


def delete_file(file_id: int) -> None:
    with connect() as database:
        database.execute("DELETE FROM audio_file WHERE id = ?", (file_id,))
