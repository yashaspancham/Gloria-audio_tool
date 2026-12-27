"""Sizes, spacing and colours for the player bar."""

from __future__ import annotations

from typing import TYPE_CHECKING

from android.content.res import ColorStateList
from android.graphics import Color
from android.text import TextUtils
from android.view import Gravity
from android.widget import LinearLayout
from toga.style import Pack

from gloria.gui.android import to_pixels

if TYPE_CHECKING:
    from gloria.gui.widgets.player_bar.player_bar import PlayerBar

BAR = Pack(height=104)
BACKGROUND = "#26808080"
PROGRESS = "#C62828"
ICON_SIZE = 48
ICON_SPACE = 8
NAME_TEXT = 18
TIME_TEXT = 12
SIDE_SPACE = 8


def style_bar(bar: PlayerBar) -> None:
    space = to_pixels(SIDE_SPACE)
    bar.content.setOrientation(LinearLayout.VERTICAL)
    bar.content.setGravity(Gravity.CENTER_VERTICAL)
    bar.content.setPadding(space, 0, space, 0)
    bar.content.setBackgroundColor(Color.parseColor(BACKGROUND))
    for row in (bar.top_row, bar.bottom_row):
        row.setGravity(Gravity.CENTER_VERTICAL)
        row.setLayoutParams(
            LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT,
                LinearLayout.LayoutParams.WRAP_CONTENT,
            )
        )
    bar.bottom_row.setPadding(space, 0, 0, 0)
    for icon in (bar.play_icon, bar.previous_icon, bar.next_icon):
        size = to_pixels(ICON_SIZE)
        icon.setLayoutParams(LinearLayout.LayoutParams(size, size))
        inside = to_pixels(ICON_SPACE)
        icon.setPadding(inside, inside, inside, inside)
        icon.setColorFilter(bar.name.getCurrentTextColor())
    bar.name.setTextSize(NAME_TEXT)
    bar.name.setGravity(Gravity.CENTER)
    bar.name.setSingleLine(True)
    bar.name.setEllipsize(TextUtils.TruncateAt.END)
    bar.name.setLayoutParams(_fill_the_rest())
    bar.time.setTextSize(TIME_TEXT)
    bar.seek_bar.setLayoutParams(_fill_the_rest())
    red = ColorStateList.valueOf(Color.parseColor(PROGRESS))
    bar.seek_bar.setProgressTintList(red)
    bar.seek_bar.setThumbTintList(red)


def _fill_the_rest() -> LinearLayout.LayoutParams:
    return LinearLayout.LayoutParams(0, LinearLayout.LayoutParams.WRAP_CONTENT, 1.0)
