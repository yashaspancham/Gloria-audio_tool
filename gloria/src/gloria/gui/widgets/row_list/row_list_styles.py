"""Sizes and spacing for rows."""

from __future__ import annotations

from typing import TYPE_CHECKING

from android.graphics import Color
from android.text import TextUtils
from android.view import Gravity
from android.widget import LinearLayout
from toga.style import Pack

from gloria.gui.android import to_pixels

if TYPE_CHECKING:
    from gloria.gui.widgets.row_list.row import Row

LIST = Pack(flex=1)
ROW_HEIGHT = 72
SIDE_SPACE = 8
LEFT_WIDTH = 72
ICON_SIZE = 32
LENGTH_TEXT = 12
NAME_TEXT = 18
NAME_SPACE = 8
MENU_SIZE = 48
MENU_TEXT = 22
# Half see-through grey, so it works in light and dark mode.
CURRENT_ROW = "#40808080"


def style_row(row: Row) -> None:
    row.native.setGravity(Gravity.CENTER_VERTICAL)
    row.left_side.setOrientation(LinearLayout.VERTICAL)
    row.left_side.setGravity(Gravity.CENTER)
    row.left_side.setLayoutParams(
        LinearLayout.LayoutParams(to_pixels(LEFT_WIDTH), to_pixels(ROW_HEIGHT))
    )
    icon = to_pixels(ICON_SIZE)
    row.play_icon.setLayoutParams(LinearLayout.LayoutParams(icon, icon))
    row.play_icon.setColorFilter(row.name.getCurrentTextColor())
    row.native.setMinimumHeight(to_pixels(ROW_HEIGHT))
    row.native.setPadding(to_pixels(SIDE_SPACE), 0, to_pixels(SIDE_SPACE), 0)
    row.length.setTextSize(LENGTH_TEXT)
    row.name.setTextSize(NAME_TEXT)
    row.name.setPadding(to_pixels(NAME_SPACE), 0, 0, 0)
    row.name.setSingleLine(True)
    row.name.setEllipsize(TextUtils.TruncateAt.END)
    fill_the_rest = LinearLayout.LayoutParams(
        0, LinearLayout.LayoutParams.WRAP_CONTENT, 1.0
    )
    row.name.setLayoutParams(fill_the_rest)
    menu = to_pixels(MENU_SIZE)
    row.menu_icon.setLayoutParams(LinearLayout.LayoutParams(menu, menu))
    row.menu_icon.setGravity(Gravity.CENTER)
    row.menu_icon.setTextSize(MENU_TEXT)


def mark_current(row: Row, is_current: bool) -> None:
    color = Color.parseColor(CURRENT_ROW) if is_current else Color.TRANSPARENT
    row.native.setBackgroundColor(color)
