"""A scrolling list of groups or files.

Android's own list only creates the rows that are on the screen, so a group with
hundreds of files opens as fast as a small one.
"""

from collections.abc import Callable

import toga
from android.view import ViewGroup
from android.widget import ListView

from gloria.database.models import AudioFile, AudioGroup
from gloria.gui.widgets.row_list import row_list_styles as styles
from gloria.gui.widgets.row_list.row_list_methods import RowListMethods
from gloria.gui.widgets.row_list.rows_adapter import RowsAdapter

Item = AudioGroup | AudioFile


class RowList(toga.Box, RowListMethods):
    def __init__(
        self,
        items: list[Item],
        on_open: Callable[[Item], None],
        on_play: Callable[[Item], None],
        on_edit: Callable[[Item], None],
        on_delete: Callable[[Item], None],
    ) -> None:
        super().__init__(style=styles.LIST)
        self.items = items
        self.on_open = on_open
        self.on_play = on_play
        self.on_edit = on_edit
        self.on_delete = on_delete
        self.current_id: int | None = None
        self.is_playing = False
        self.adapter = RowsAdapter(self)
        native_list = ListView(self._impl.native.getContext())
        native_list.setDivider(None)
        native_list.setAdapter(self.adapter)
        fill = ViewGroup.LayoutParams.MATCH_PARENT
        self._impl.native.addView(native_list, fill, fill)
