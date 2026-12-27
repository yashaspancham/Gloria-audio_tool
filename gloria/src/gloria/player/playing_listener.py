"""Tells the app when anything about the playback changes, whatever caused it."""

from collections.abc import Callable

from androidx.media3.common import PlaybackException, Player
from java import Override, jvoid, static_proxy


class PlayingListener(static_proxy(None, Player.Listener)):
    def __init__(
        self, on_changed: Callable[[], None], on_error: Callable[[], None]
    ) -> None:
        super().__init__()
        self.on_changed = on_changed
        self.on_error = on_error

    @Override(jvoid, [Player, Player.Events])
    def onEvents(self, player: Player, events: Player.Events) -> None:
        self.on_changed()

    @Override(jvoid, [PlaybackException])
    def onPlayerError(self, error: PlaybackException) -> None:
        print(f"Playback error: {error.getErrorCodeName()}: {error}")
        self.on_error()
