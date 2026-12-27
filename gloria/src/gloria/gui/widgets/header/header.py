"""The top of a screen: an optional back arrow, a title and an import button."""

from collections.abc import Callable

import toga

from gloria.gui.widgets.header import header_styles as styles
from gloria.gui.widgets.header.header_functions import shorten_title
from gloria.gui.widgets.header.header_methods import HeaderMethods


class Header(toga.Box, HeaderMethods):
    def __init__(
        self,
        title: str,
        on_import: Callable[[], None],
        on_back: Callable[[], None] | None = None,
    ) -> None:
        super().__init__(style=styles.HEADER)
        self.back_icon = toga.Label("←", style=styles.ICON)
        self.title = toga.Label(shorten_title(title), style=styles.TITLE)
        self.import_icon = toga.Label("+", style=styles.IMPORT_ICON)
        if on_back is not None:
            self.add(self.back_icon)
        self.add(self.title, self.import_icon)
        self.connect_taps(on_import, on_back)
