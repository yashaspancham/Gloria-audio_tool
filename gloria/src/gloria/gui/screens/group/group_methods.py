"""What happens when the user taps something on the group screen."""

from __future__ import annotations

from typing import TYPE_CHECKING

from gloria.database.files import files_in_group
from gloria.database.models import AudioFile
from gloria.gui.changing import ask_and_rename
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
            self.reload()
            self.navigator.playback.add_new_files(self.group_id, self.rows.items)

    def play_file(self: GroupScreen, file: AudioFile) -> None:
        playback = self.navigator.playback
        if file.id == playback.file_id:
            playback.toggle()
        else:
            playback.play(self.rows.items, start=file)

    def edit_file(self: GroupScreen, file: AudioFile) -> None:
        start_task(self.rename_file(file))

    async def rename_file(self: GroupScreen, file: AudioFile) -> None:
        new_name = await ask_and_rename(file)
        if new_name:
            self.navigator.playback.rename_file(file.id, new_name)
            self.reload()

    def delete_file(self: GroupScreen, file: AudioFile) -> None:
        """Deleting is added with F11."""

    def reload(self: GroupScreen) -> None:
        self.rows.set_items(files_in_group(self.group_id))

    def show_playback(self: GroupScreen) -> None:
        playback = self.navigator.playback
        self.rows.show_playing(playback.file_id, playback.is_playing)
