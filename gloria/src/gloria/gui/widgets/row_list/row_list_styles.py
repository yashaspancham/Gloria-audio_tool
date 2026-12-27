"""Sizes and spacing for rows."""

from __future__ import annotations

from typing import TYPE_CHECKING

from android.text import TextUtils
from android.view import Gravity
from android.widget import LinearLayout
from toga.style import Pack

from gloria.gui.android import to_pixels

if TYPE_CHECKING:
    from gloria.gui.widgets.row_list.row import Row

LIST = Pack(flex=1)
ROW_HEIGHT = 64
SIDE_SPACE = 16
LENGTH_WIDTH = 64
LENGTH_TEXT = 12
NAME_TEXT = 18


def style_row(row: Row) -> None:
    row.native.setGravity(Gravity.CENTER_VERTICAL)
    row.native.setMinimumHeight(to_pixels(ROW_HEIGHT))
    row.native.setPadding(to_pixels(SIDE_SPACE), 0, to_pixels(SIDE_SPACE), 0)
    row.length.setTextSize(LENGTH_TEXT)
    row.length.setWidth(to_pixels(LENGTH_WIDTH))
    row.name.setTextSize(NAME_TEXT)
    row.name.setSingleLine(True)
    row.name.setEllipsize(TextUtils.TruncateAt.END)
    fill_the_rest = LinearLayout.LayoutParams(
        0, LinearLayout.LayoutParams.WRAP_CONTENT, 1.0
    )
    row.name.setLayoutParams(fill_the_rest)
