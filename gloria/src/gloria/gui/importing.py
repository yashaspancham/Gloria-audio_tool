"""The steps of an import, the same for the home page and a group."""

import asyncio
import traceback
from collections.abc import Awaitable, Callable
from typing import TypeVar

from gloria.gui import messages
from gloria.gui.dialogs.no_space.no_space import NoSpaceDialog
from gloria.gui.screens.loading.loading import LoadingScreen
from gloria.gui.toasts.message_toast.message_toast import show_error
from gloria.importer.importer import import_as_new_group, import_into_group
from gloria.importer.picked_file import PickedFile
from gloria.importer.storage import has_space_for
from gloria.importer.supported import only_supported

Picked = TypeVar("Picked")


async def pick(picker: Callable[[], Awaitable[Picked]]) -> Picked | None:
    """Open a file or folder picker. None means nothing was picked."""
    try:
        return await picker()
    except Exception:
        # For example, an SD card that was taken out, or a cloud file while offline.
        traceback.print_exc()
        show_error(messages.UNABLE_TO_IMPORT)
        return None


async def import_files(
    files: list[PickedFile], new_group: str | None = None, group_id: int | None = None
) -> bool:
    """Import into the group with group_id, or into a new group.

    A new group without a name is named after its first file.
    Returns whether anything was imported.
    """
    files = only_supported(files)
    if not files:
        show_error(messages.NO_SUPPORTED_AUDIO)
        return False
    if not has_space_for(files):
        await NoSpaceDialog().ask()
        return False
    try:
        with LoadingScreen():
            if group_id is None:
                name = new_group or files[0].name
                await asyncio.to_thread(import_as_new_group, name, files)
            else:
                await asyncio.to_thread(import_into_group, group_id, files)
    except Exception:
        traceback.print_exc()
        show_error(messages.UNABLE_TO_IMPORT)
        return False
    return True
