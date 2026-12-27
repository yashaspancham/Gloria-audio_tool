"""What happens when the user taps something on the group screen."""

from __future__ import annotations

from typing import TYPE_CHECKING

from gloria.database.models import AudioFile

if TYPE_CHECKING:
    from gloria.gui.screens.group.group import GroupScreen


class GroupMethods:
    def start_import(self: GroupScreen) -> None:
        """Importing into a group is added with F3."""

    def play_file(self: GroupScreen, file: AudioFile) -> None:
        """Playing is added with F12."""
