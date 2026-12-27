"""Tells the app when audio starts or stops, whatever caused it."""

from collections.abc import Callable

from androidx.media3.common import Player
from java import Override, jboolean, jvoid, static_proxy


class PlayingListener(static_proxy(None, Player.Listener)):
    def __init__(self, on_playing_changed: Callable[[bool], None]) -> None:
        super().__init__()
        self.on_playing_changed = on_playing_changed

    @Override(jvoid, [jboolean])
    def onIsPlayingChanged(self, is_playing: bool) -> None:
        self.on_playing_changed(is_playing)
