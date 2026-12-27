"""What happens when the user taps something on the home page."""

from __future__ import annotations

from typing import TYPE_CHECKING

from gloria.database.files import files_in_group
from gloria.database.groups import all_groups
from gloria.database.models import AudioGroup
from gloria.gui import messages
from gloria.gui.changing import ask_and_delete, ask_and_rename
from gloria.gui.dialogs.import_choice.import_choice import ImportChoiceDialog
from gloria.gui.importing import import_files, pick
from gloria.gui.tasks import start_task
from gloria.importer.deleter import delete_whole_group
from gloria.importer.file_picker import pick_files
from gloria.importer.folder_picker import pick_folder

if TYPE_CHECKING:
    from gloria.gui.screens.home.home import HomeScreen


class HomeMethods:
    def start_import(self: HomeScreen) -> None:
        start_task(self.ask_and_import())

    async def ask_and_import(self: HomeScreen) -> None:
        choice = await ImportChoiceDialog().ask()
        if choice == messages.FILE:
            await self.import_picked_files()
        elif choice == messages.FOLDER:
            await self.import_picked_folder()

    async def import_picked_files(self: HomeScreen) -> None:
        files = await pick(pick_files)
        if files and await import_files(files):
            self.navigator.show_home()

    async def import_picked_folder(self: HomeScreen) -> None:
        folder = await pick(pick_folder)
        if folder and await import_files(folder.files, new_group=folder.name):
            self.navigator.show_home()

    def open_group(self: HomeScreen, group: AudioGroup) -> None:
        self.navigator.show_group(group.id)

    def play_group(self: HomeScreen, group: AudioGroup) -> None:
        playback = self.navigator.playback
        if group.id == playback.group_id:
            playback.toggle()
        else:
            files = files_in_group(group.id)
            playback.play(files, start=files[0])

    def edit_group(self: HomeScreen, group: AudioGroup) -> None:
        start_task(self.rename_group(group))

    async def rename_group(self: HomeScreen, group: AudioGroup) -> None:
        if await ask_and_rename(group):
            self.rows.set_items(all_groups())

    def delete_group(self: HomeScreen, group: AudioGroup) -> None:
        start_task(self.confirm_and_delete(group))

    async def confirm_and_delete(self: HomeScreen, group: AudioGroup) -> None:
        def delete() -> None:
            self.navigator.playback.stop_group(group.id)
            delete_whole_group(group.id)

        if await ask_and_delete(group.name, messages.DELETE_GROUP, delete):
            self.navigator.show_home()

    def show_playback(self: HomeScreen) -> None:
        playback = self.navigator.playback
        self.rows.show_playing(playback.group_id, playback.is_playing)
