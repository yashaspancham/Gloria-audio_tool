"""Decides which screen is showing, and keeps it up to date with the playback."""

import toga

from gloria.gui import android, messages
from gloria.gui.screens.group.group import GroupScreen
from gloria.gui.screens.home.home import HomeScreen
from gloria.gui.toasts.message_toast.message_toast import show_error
from gloria.player.playback import Playback


class Navigator:
    def __init__(self, window: toga.Window, playback: Playback) -> None:
        self.window = window
        self.playback = playback
        self.screen: HomeScreen | GroupScreen | None = None
        playback.on_changed = self.show_playback
        playback.on_error = self.show_playback_error

    def show_home(self) -> None:
        android.set_back_action(android.send_to_background)
        self._show(HomeScreen(self))

    def show_group(self, group_id: int) -> None:
        android.set_back_action(self.show_home)
        self._show(GroupScreen(self, group_id))

    def show_playback(self) -> None:
        self.screen.show_playback()

    def show_playback_error(self, file_name: str) -> None:
        show_error(messages.UNABLE_TO_PLAY.format(name=file_name))

    def _show(self, screen: HomeScreen | GroupScreen) -> None:
        self.screen = screen
        self.window.content = screen
        self.show_playback()
