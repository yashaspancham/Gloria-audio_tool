"""Decides which screen is showing."""

import toga

from gloria.gui import android
from gloria.gui.screens.group.group import GroupScreen
from gloria.gui.screens.home.home import HomeScreen


class Navigator:
    def __init__(self, window: toga.Window) -> None:
        self.window = window

    def show_home(self) -> None:
        android.set_back_action(android.send_to_background)
        self.window.content = HomeScreen(self)

    def show_group(self, group_id: int) -> None:
        android.set_back_action(self.show_home)
        self.window.content = GroupScreen(self, group_id)
