"""What happens when the user taps something on the home page."""

from __future__ import annotations

from typing import TYPE_CHECKING

from gloria.database.models import AudioGroup

if TYPE_CHECKING:
    from gloria.gui.screens.home.home import HomeScreen


class HomeMethods:
    def start_import(self: HomeScreen) -> None:
        """Importing is added with F2 and F1."""

    def open_group(self: HomeScreen, group: AudioGroup) -> None:
        self.navigator.show_group(group.id)
