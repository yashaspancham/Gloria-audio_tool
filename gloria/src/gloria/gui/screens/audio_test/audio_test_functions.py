"""Small helpers for the audio test screen."""

from gloria.gui import messages


def button_text(is_playing: bool) -> str:
    return messages.PAUSE if is_playing else messages.PLAY


def status_text(is_playing: bool) -> str:
    return messages.STATUS_PLAYING if is_playing else messages.STATUS_PAUSED
