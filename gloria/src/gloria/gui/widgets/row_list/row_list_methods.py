"""What the list does when the user taps a row, or when the playback changes."""

from __future__ import annotations

from typing import TYPE_CHECKING

from android.view import View

from gloria.gui.widgets.row_menu.row_menu import show_row_menu

if TYPE_CHECKING:
    from gloria.gui.widgets.row_list.row_list import Item, RowList


class RowListMethods:
    def open_row(self: RowList, position: int) -> None:
        self.on_open(self.items[position])

    def play_row(self: RowList, position: int) -> None:
        self.on_play(self.items[position])

    def open_menu(self: RowList, position: int, icon: View) -> None:
        item = self.items[position]
        show_row_menu(
            icon,
            on_edit=lambda: self.on_edit(item),
            on_delete=lambda: self.on_delete(item),
        )

    def set_items(self: RowList, items: list[Item]) -> None:
        """Show changed items without scrolling back to the top."""
        self.items = items
        self.adapter.items_changed()

    def show_playing(self: RowList, current_id: int | None, is_playing: bool) -> None:
        """Highlight the current row and switch its button between play and pause."""
        if (current_id, is_playing) == (self.current_id, self.is_playing):
            return
        self.current_id = current_id
        self.is_playing = is_playing
        for row in self.adapter.rows.values():
            # Rows that are waiting to be reused can be past the end.
            if row.position < len(self.items):
                row.show(row.position)
