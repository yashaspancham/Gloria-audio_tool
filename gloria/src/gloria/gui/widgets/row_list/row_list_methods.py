"""What the list does when the user taps a row, or when the playback changes."""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from gloria.gui.widgets.row_list.row_list import RowList


class RowListMethods:
    def open_row(self: RowList, position: int) -> None:
        self.on_open(self.items[position])

    def play_row(self: RowList, position: int) -> None:
        self.on_play(self.items[position])

    def show_playing(self: RowList, current_id: int | None, is_playing: bool) -> None:
        """Highlight the current row and switch its button between play and pause."""
        if (current_id, is_playing) == (self.current_id, self.is_playing):
            return
        self.current_id = current_id
        self.is_playing = is_playing
        for row in self.adapter.rows.values():
            row.show(row.position)
