"""Opens Android's file picker, showing only audio files."""

from collections.abc import Callable

import toga
from android.app import Activity
from android.content import Intent
from android.net import Uri
from android.provider import OpenableColumns


def pick_audio(on_picked: Callable[[str, str], None]) -> None:
    """Call on_picked with the file's address and name, unless the user cancels."""

    def on_complete(result_code: int, data: Intent | None) -> None:
        if result_code == Activity.RESULT_OK and data is not None:
            uri = data.getData()
            on_picked(uri.toString(), _file_name(uri))

    intent = Intent(Intent.ACTION_OPEN_DOCUMENT)
    intent.addCategory(Intent.CATEGORY_OPENABLE)
    intent.setType("audio/*")
    toga.App.app._impl.start_activity(intent, on_complete=on_complete)


def _file_name(uri: Uri) -> str:
    resolver = toga.App.app._impl.native.getContentResolver()
    cursor = resolver.query(uri, None, None, None, None)
    try:
        cursor.moveToFirst()
        return cursor.getString(cursor.getColumnIndex(OpenableColumns.DISPLAY_NAME))
    finally:
        cursor.close()
