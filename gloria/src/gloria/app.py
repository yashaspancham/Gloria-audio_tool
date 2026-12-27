"""Starts the app."""

import toga

from gloria.gui.screens.audio_test.audio_test import AudioTestScreen


class Gloria(toga.App):
    def startup(self) -> None:
        self.main_window = toga.MainWindow(title=self.formal_name)
        self.main_window.content = AudioTestScreen()
        self.main_window.show()


def main() -> toga.App:
    return Gloria()
