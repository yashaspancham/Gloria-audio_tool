"""Starts the app."""

import toga

from gloria.database.connection import set_up_database
from gloria.gui.navigation import Navigator
from gloria.importer.storage import delete_leftovers


class Gloria(toga.App):
    def startup(self) -> None:
        set_up_database(self.paths.data / "gloria.db")
        delete_leftovers()
        # A plain Window has no title bar: each screen shows its own header.
        self.main_window = toga.Window(title=self.formal_name)
        self.navigator = Navigator(self.main_window)
        self.navigator.show_home()
        self.main_window.show()


def main() -> toga.App:
    return Gloria()
