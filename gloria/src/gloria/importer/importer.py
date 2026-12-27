"""Imports the files the user picked."""

from gloria.database.files import add_files
from gloria.database.groups import add_group
from gloria.importer.picked_file import PickedFile
from gloria.importer.storage import copy_files, delete_copies


def import_as_new_group(name: str, files: list[PickedFile]) -> None:
    copies = copy_files(files)
    try:
        add_group(name, copies)
    except Exception:
        delete_copies([copy.stored_name for copy in copies])
        raise


def import_into_group(group_id: int, files: list[PickedFile]) -> None:
    copies = copy_files(files)
    try:
        add_files(group_id, copies)
    except Exception:
        delete_copies([copy.stored_name for copy in copies])
        raise
