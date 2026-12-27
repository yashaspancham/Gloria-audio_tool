"""Starts the app."""

import toga

from gloria.gui.navigation import Navigator


class Gloria(toga.App):
    def startup(self) -> None:
        # A plain Window has no title bar: each screen shows its own header.
        self.main_window = toga.Window(title=self.formal_name)
        self.navigator = Navigator(self.main_window)
        self.navigator.show_home()
        self.main_window.show()


def main() -> toga.App:
    return Gloria()
