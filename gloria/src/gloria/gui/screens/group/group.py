"""The group screen: the group's name and its files."""

from __future__ import annotations

from typing import TYPE_CHECKING

import toga

from gloria.database.files import files_in_group
from gloria.database.groups import get_group
from gloria.gui.screens.group import group_styles as styles
from gloria.gui.screens.group.group_methods import GroupMethods
from gloria.gui.widgets.header.header import Header
from gloria.gui.widgets.row_list.row_list import RowList

if TYPE_CHECKING:
    from gloria.gui.navigation import Navigator


class GroupScreen(toga.Box, GroupMethods):
    def __init__(self, navigator: Navigator, group_id: int) -> None:
        super().__init__(style=styles.SCREEN)
        self.navigator = navigator
        self.group_id = group_id
        self.add(
            Header(
                get_group(group_id).name,
                on_import=self.start_import,
                on_back=navigator.show_home,
            )
        )
        self.rows = RowList(
            files_in_group(group_id),
            on_open=self.play_file,
            on_play=self.play_file,
            on_edit=self.edit_file,
            on_delete=self.delete_file,
        )
        self.add(self.rows)
