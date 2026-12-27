"""What the player bar does when it is tapped, and how it follows the playback."""

from __future__ import annotations

import asyncio
from typing import TYPE_CHECKING

from android.widget import SeekBar
from java import dynamic_proxy

from gloria.gui import messages
from gloria.gui.android import TapListener, app_is_visible
from gloria.gui.icons import PAUSE, PLAY
from gloria.gui.tasks import start_task
from gloria.gui.time_text import format_time

if TYPE_CHECKING:
    from gloria.gui.widgets.player_bar.player_bar import PlayerBar

SECONDS_BETWEEN_UPDATES = 0.5


class SeekListener(dynamic_proxy(SeekBar.OnSeekBarChangeListener)):
    def __init__(self, bar: PlayerBar) -> None:
        super().__init__()
        self.bar = bar

    def onStartTrackingTouch(self, seek_bar: SeekBar) -> None:
        self.bar.is_seeking = True

    def onProgressChanged(self, seek_bar: SeekBar, value: int, by_user: bool) -> None:
        if by_user:
            self.bar.show_time(value)

    def onStopTrackingTouch(self, seek_bar: SeekBar) -> None:
        self.bar.is_seeking = False
        self.bar.playback.seek(seek_bar.getProgress())


class PlayerBarMethods:
    def connect_taps(self: PlayerBar) -> None:
        self.play_icon.setOnClickListener(TapListener(self.playback.toggle))
        self.previous_icon.setOnClickListener(TapListener(self.playback.previous))
        self.previous_icon.setContentDescription(messages.PREVIOUS)
        self.next_icon.setOnClickListener(TapListener(self.playback.next))
        self.next_icon.setContentDescription(messages.NEXT)
        self.seek_bar.setOnSeekBarChangeListener(SeekListener(self))

    def show_playback(self: PlayerBar) -> None:
        playing = self.playback.is_playing
        self.play_icon.setImageResource(PAUSE if playing else PLAY)
        self.play_icon.setContentDescription(messages.PAUSE if playing else messages.PLAY)
        self.name.setText(self.playback.file_name)
        self.show_position()
        if playing and not self.is_ticking:
            start_task(self.follow_position())

    async def follow_position(self: PlayerBar) -> None:
        """Keep the time moving while the audio plays."""
        self.is_ticking = True
        try:
            while self.playback.is_playing:
                if app_is_visible():
                    self.show_position()
                await asyncio.sleep(SECONDS_BETWEEN_UPDATES)
        finally:
            self.is_ticking = False

    def show_position(self: PlayerBar) -> None:
        if self.is_seeking:
            return
        self.seek_bar.setMax(self.playback.duration_ms)
        self.seek_bar.setProgress(self.playback.position_ms)
        self.show_time(self.playback.position_ms)

    def show_time(self: PlayerBar, position_ms: int) -> None:
        length = format_time(self.playback.duration_ms)
        self.time.setText(f"{format_time(position_ms)}/{length}")
