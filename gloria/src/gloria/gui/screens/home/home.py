"""The home page: all groups, or an import hint if there are none."""

from __future__ import annotations

from typing import TYPE_CHECKING

import toga

from gloria.database.groups import all_groups
from gloria.gui import messages
from gloria.gui.screens.home import home_styles as styles
from gloria.gui.screens.home.home_methods import HomeMethods
from gloria.gui.widgets.header.header import Header
from gloria.gui.widgets.row_list.row_list import RowList

if TYPE_CHECKING:
    from gloria.gui.navigation import Navigator


class HomeScreen(toga.Box, HomeMethods):
    def __init__(self, navigator: Navigator) -> None:
        super().__init__(style=styles.SCREEN)
        self.navigator = navigator
        self.add(Header("", on_import=self.start_import))
        self.rows = RowList(
            all_groups(),
            on_open=self.open_group,
            on_play=self.play_group,
            on_edit=self.edit_group,
            on_delete=self.delete_group,
        )
        self.add(self.rows if self.rows.items else self._empty_hint())

    def _empty_hint(self) -> toga.Box:
        hint = toga.Label(messages.EMPTY_HOME, style=styles.HINT)
        return toga.Box(children=[hint], style=styles.EMPTY)
