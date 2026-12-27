"""Opens Android's folder picker and lists everything in the chosen folder."""

import asyncio
import re

from android.content import Intent
from android.net import Uri
from android.provider import DocumentsContract

from gloria.importer.activity import content_resolver, open_and_wait
from gloria.importer.picked_file import PickedFile, PickedFolder

Document = DocumentsContract.Document
COLUMNS = [
    Document.COLUMN_DOCUMENT_ID,
    Document.COLUMN_DISPLAY_NAME,
    Document.COLUMN_MIME_TYPE,
    Document.COLUMN_SIZE,
]


async def pick_folder() -> PickedFolder | None:
    """Return the chosen folder, or None if the user cancelled."""
    data = await open_and_wait(Intent(Intent.ACTION_OPEN_DOCUMENT_TREE))
    if data is None:
        return None
    # A big folder can take a while, so do not hold up the screen.
    return await asyncio.to_thread(_read_folder, data.getData())


def _read_folder(tree: Uri) -> PickedFolder:
    folder_id = DocumentsContract.getTreeDocumentId(tree)
    folder = DocumentsContract.buildDocumentUriUsingTree(tree, folder_id)
    name = _query(folder)[0][1]
    return PickedFolder(name, _list_files(tree, folder_id))


def _list_files(tree: Uri, folder_id: str) -> list[PickedFile]:
    """The folder's own files by name, then those of each subfolder."""
    children = DocumentsContract.buildChildDocumentsUriUsingTree(tree, folder_id)
    files, subfolders = [], []
    for item_id, name, kind, size in sorted(_query(children), key=_by_name):
        if kind == Document.MIME_TYPE_DIR:
            subfolders.append(item_id)
        else:
            uri = DocumentsContract.buildDocumentUriUsingTree(tree, item_id)
            files.append(PickedFile(uri.toString(), name, size))
    for subfolder_id in subfolders:
        files += _list_files(tree, subfolder_id)
    return files


def _query(uri: Uri) -> list[tuple[str, str, str, int]]:
    cursor = content_resolver().query(uri, COLUMNS, None, None, None)
    if cursor is None:
        raise OSError("Android could not read the folder")
    rows = []
    try:
        while cursor.moveToNext():
            texts = [cursor.getString(column) for column in range(3)]
            rows.append((*texts, cursor.getLong(3)))
    finally:
        cursor.close()
    return rows


def _by_name(row: tuple[str, str, str, int]) -> list[tuple[int, int | str]]:
    """Sort like people do: "Part 2" comes before "Part 10"."""
    parts = re.split(r"(\d+)", row[1].lower())
    return [(0, int(part)) if part.isdigit() else (1, part) for part in parts]
