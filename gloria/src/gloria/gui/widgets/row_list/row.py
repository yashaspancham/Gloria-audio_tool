"""One row: a play button with the length under it, the name and a menu."""

from __future__ import annotations

from typing import TYPE_CHECKING

from android.content import Context
from android.view import View
from android.widget import ImageView, LinearLayout, TextView

from gloria.gui import messages
from gloria.gui.android import TapListener
from gloria.gui.icons import PAUSE, PLAY
from gloria.gui.widgets.row_list import row_list_styles as styles
from gloria.gui.time_text import format_time

if TYPE_CHECKING:
    from gloria.gui.widgets.row_list.row_list import RowList


class Row:
    def __init__(self, row_list: RowList, context: Context) -> None:
        self.row_list = row_list
        self.position = 0
        self.play_icon = ImageView(context)
        self.length = TextView(context)
        self.left_side = LinearLayout(context)
        self.left_side.addView(self.play_icon)
        self.left_side.addView(self.length)
        self.name = TextView(context)
        self.menu_icon = TextView(context)
        self.menu_icon.setText("☰")
        self.native = LinearLayout(context)
        self.native.setId(View.generateViewId())
        self.native.addView(self.left_side)
        self.native.addView(self.name)
        self.native.addView(self.menu_icon)
        styles.style_row(self)
        self.native.setOnClickListener(TapListener(self._open))
        self.left_side.setOnClickListener(TapListener(self._play))
        self.menu_icon.setOnClickListener(TapListener(self._open_menu))

    def show(self, position: int) -> None:
        self.position = position
        item = self.row_list.items[position]
        self.name.setText(item.name)
        self.length.setText(format_time(item.duration_ms))
        is_current = item.id == self.row_list.current_id
        is_playing = is_current and self.row_list.is_playing
        self.play_icon.setImageResource(PAUSE if is_playing else PLAY)
        action = messages.PAUSE if is_playing else messages.PLAY
        self.left_side.setContentDescription(f"{action} {item.name}")
        self.menu_icon.setContentDescription(f"{messages.MENU} {item.name}")
        styles.mark_current(self, is_current)

    def _open(self) -> None:
        self.row_list.open_row(self.position)

    def _play(self) -> None:
        self.row_list.play_row(self.position)

    def _open_menu(self) -> None:
        self.row_list.open_menu(self.position, self.menu_icon)
