"""What happens when the user taps something on the home page."""

from __future__ import annotations

from typing import TYPE_CHECKING

from gloria.database.models import AudioGroup
from gloria.gui import messages
from gloria.gui.dialogs.import_choice.import_choice import ImportChoiceDialog
from gloria.gui.importing import import_files
from gloria.gui.tasks import start_task
from gloria.importer.file_picker import pick_files

if TYPE_CHECKING:
    from gloria.gui.screens.home.home import HomeScreen


class HomeMethods:
    def start_import(self: HomeScreen) -> None:
        start_task(self.ask_and_import())

    async def ask_and_import(self: HomeScreen) -> None:
        choice = await ImportChoiceDialog().ask()
        if choice == messages.FILE:
            files = await pick_files()
            if files and await import_files(files):
                self.navigator.show_home()

    def open_group(self: HomeScreen, group: AudioGroup) -> None:
        self.navigator.show_group(group.id)
