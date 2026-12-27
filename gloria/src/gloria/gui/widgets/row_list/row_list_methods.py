"""What the list does when the user taps a row."""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from gloria.gui.widgets.row_list.row_list import RowList


class RowListMethods:
    def open_row(self: RowList, position: int) -> None:
        self.on_open(self.items[position])
