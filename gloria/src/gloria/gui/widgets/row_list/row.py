"""One row: the length, the name and, later, its buttons."""

from __future__ import annotations

from typing import TYPE_CHECKING

from android.content import Context
from android.view import View
from android.widget import LinearLayout, TextView

from gloria.gui.android import TapListener
from gloria.gui.widgets.row_list import row_list_styles as styles
from gloria.gui.widgets.row_list.row_list_functions import format_time

if TYPE_CHECKING:
    from gloria.gui.widgets.row_list.row_list import RowList


class Row:
    def __init__(self, row_list: RowList, context: Context) -> None:
        self.row_list = row_list
        self.position = 0
        self.length = TextView(context)
        self.name = TextView(context)
        self.native = LinearLayout(context)
        self.native.setId(View.generateViewId())
        self.native.addView(self.length)
        self.native.addView(self.name)
        styles.style_row(self)
        self.native.setOnClickListener(TapListener(self._open))

    def show(self, position: int) -> None:
        self.position = position
        item = self.row_list.items[position]
        self.name.setText(item.name)
        self.length.setText(format_time(item.duration_ms))

    def _open(self) -> None:
        self.row_list.open_row(self.position)
