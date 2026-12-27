"""Saves and reads groups."""

import time

from gloria.database.connection import connect
from gloria.database.files import insert_files
from gloria.database.models import AudioGroup, NewFile

SELECT_GROUPS = """
SELECT audio_group.id, audio_group.name,
    COALESCE(SUM(audio_file.duration_ms), 0) AS duration_ms
FROM audio_group LEFT JOIN audio_file ON audio_file.group_id = audio_group.id
"""


def all_groups() -> list[AudioGroup]:
    """Oldest group first."""
    with connect() as database:
        rows = database.execute(
            SELECT_GROUPS + "GROUP BY audio_group.id ORDER BY audio_group.id"
        )
        return [AudioGroup(**row) for row in rows]


def get_group(group_id: int) -> AudioGroup:
    with connect() as database:
        row = database.execute(
            SELECT_GROUPS + "WHERE audio_group.id = ? GROUP BY audio_group.id",
            (group_id,),
        ).fetchone()
        return AudioGroup(**row)


def add_group(name: str, files: list[NewFile]) -> int:
    """Save a group together with its files, and return the group's id."""
    with connect() as database:
        group_id = database.execute(
            "INSERT INTO audio_group (name, created_at) VALUES (?, ?)",
            (name, int(time.time())),
        ).lastrowid
        insert_files(database, group_id, files)
        return group_id


def rename_group(group_id: int, name: str) -> None:
    with connect() as database:
        database.execute(
            "UPDATE audio_group SET name = ? WHERE id = ?", (name, group_id)
        )


def delete_group(group_id: int) -> None:
    """Also deletes the details of the group's files."""
    with connect() as database:
        database.execute("DELETE FROM audio_group WHERE id = ?", (group_id,))
