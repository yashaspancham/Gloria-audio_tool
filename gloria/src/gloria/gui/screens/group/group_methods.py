"""What happens when the user taps something on the group screen."""

from __future__ import annotations

from typing import TYPE_CHECKING

from gloria.database.models import AudioFile
from gloria.gui.importing import import_files, pick
from gloria.gui.tasks import start_task
from gloria.importer.file_picker import pick_files

if TYPE_CHECKING:
    from gloria.gui.screens.group.group import GroupScreen


class GroupMethods:
    def start_import(self: GroupScreen) -> None:
        start_task(self.pick_and_import())

    async def pick_and_import(self: GroupScreen) -> None:
        files = await pick(pick_files)
        if files and await import_files(files, group_id=self.group_id):
            self.navigator.show_group(self.group_id)

    def play_file(self: GroupScreen, file: AudioFile) -> None:
        """Playing is added with F12."""
