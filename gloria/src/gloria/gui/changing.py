"""The steps to rename or delete a group or file."""

import sqlite3
import traceback
from collections.abc import Callable

from gloria.database.files import rename_file
from gloria.database.groups import rename_group
from gloria.database.models import AudioFile, AudioGroup
from gloria.gui import messages
from gloria.gui.dialogs.confirm_delete.confirm_delete import ConfirmDeleteDialog
from gloria.gui.dialogs.rename.rename import RenameDialog
from gloria.gui.toasts.message_toast.message_toast import show_error, show_success


async def ask_and_rename(item: AudioGroup | AudioFile) -> str | None:
    """Return the new name, or None if nothing changed."""
    new_name = await RenameDialog(item.name).ask_name()
    if new_name is None or new_name == item.name:
        return None
    try:
        if isinstance(item, AudioGroup):
            rename_group(item.id, new_name)
        else:
            rename_file(item.id, new_name)
    except sqlite3.Error:
        traceback.print_exc()
        show_error(messages.UNABLE_TO_UPDATE.format(name=item.name))
        return None
    show_success(messages.UPDATED.format(old=item.name, new=new_name))
    return new_name


async def ask_and_delete(name: str, question: str, delete: Callable[[], None]) -> bool:
    """Return whether it was deleted."""
    if not await ConfirmDeleteDialog(question).is_confirmed():
        return False
    try:
        delete()
    except (OSError, sqlite3.Error):
        traceback.print_exc()
        show_error(messages.UNABLE_TO_DELETE.format(name=name))
        return False
    show_success(messages.DELETED.format(name=name))
    return True
