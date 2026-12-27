"""Opens Android's file picker, showing only audio files."""

import asyncio

from android.content import Intent
from android.net import Uri
from android.provider import OpenableColumns

from gloria.importer.activity import content_resolver, open_and_wait
from gloria.importer.picked_file import PickedFile


async def pick_files() -> list[PickedFile]:
    """Return the chosen files, or an empty list if the user cancelled."""
    intent = Intent(Intent.ACTION_OPEN_DOCUMENT)
    intent.addCategory(Intent.CATEGORY_OPENABLE)
    intent.setType("audio/*")
    intent.putExtra(Intent.EXTRA_ALLOW_MULTIPLE, True)
    data = await open_and_wait(intent)
    if data is None:
        return []
    # Asking about each file can take a while, so do not hold up the screen.
    return await asyncio.to_thread(_read_files, _picked_uris(data))


def _picked_uris(data: Intent) -> list[Uri]:
    """Android puts one file and several files in different places."""
    several = data.getClipData()
    if several is None:
        return [data.getData()]
    return [several.getItemAt(i).getUri() for i in range(several.getItemCount())]


def _read_files(uris: list[Uri]) -> list[PickedFile]:
    return [_read_file(uri) for uri in uris]


def _read_file(uri: Uri) -> PickedFile:
    columns = [OpenableColumns.DISPLAY_NAME, OpenableColumns.SIZE]
    cursor = content_resolver().query(uri, columns, None, None, None)
    if cursor is None:
        raise OSError("Android could not read the file's name")
    try:
        cursor.moveToFirst()
        return PickedFile(uri.toString(), cursor.getString(0), cursor.getLong(1))
    finally:
        cursor.close()
