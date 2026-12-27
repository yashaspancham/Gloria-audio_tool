"""Deletes groups and files from Gloria. The original files are never touched."""

from gloria.database.files import delete_file, files_in_group
from gloria.database.groups import delete_group
from gloria.database.models import AudioFile
from gloria.importer.storage import delete_copies


def delete_whole_group(group_id: int) -> None:
    copies = [file.stored_name for file in files_in_group(group_id)]
    # The details go first: a copy that is left behind is removed at the next start.
    delete_group(group_id)
    delete_copies(copies)


def delete_one_file(file: AudioFile) -> None:
    delete_file(file.id)
    delete_copies([file.stored_name])
