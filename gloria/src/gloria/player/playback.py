"""Plays audio with Android's Media3 player."""

from collections.abc import Callable

import toga
from android.content import Intent
from androidx.media3.common import AudioAttributes, C, MediaItem, MediaMetadata
from androidx.media3.exoplayer import ExoPlayer
from androidx.media3.session import MediaSession

from gloria.player.playback_service import SERVICE_CLASS, share_session
from gloria.player.playing_listener import PlayingListener


class Playback:
    def __init__(self, on_playing_changed: Callable[[bool], None]) -> None:
        self.context = toga.App.app._impl.native.getApplicationContext()
        self.player = self._create_player()
        self.listener = PlayingListener(on_playing_changed)
        self.player.addListener(self.listener)
        share_session(MediaSession.Builder(self.context, self.player).build())

    def play_file(self, uri: str, name: str) -> None:
        self._start_service()
        details = MediaMetadata.Builder().setTitle(name).build()
        item = MediaItem.Builder().setUri(uri).setMediaMetadata(details).build()
        self.player.setMediaItem(item)
        self.player.prepare()
        self.player.play()

    def toggle(self) -> None:
        if self.player.isPlaying():
            self.player.pause()
        else:
            self.player.play()

    def _create_player(self) -> ExoPlayer:
        attributes = (
            AudioAttributes.Builder()
            .setUsage(C.USAGE_MEDIA)
            .setContentType(C.AUDIO_CONTENT_TYPE_MUSIC)
            .build()
        )
        # True makes Media3 pause for calls and resume afterwards.
        return (
            ExoPlayer.Builder(self.context)
            .setAudioAttributes(attributes, True)
            .setHandleAudioBecomingNoisy(True)
            .setWakeMode(C.WAKE_MODE_LOCAL)
            .build()
        )

    def _start_service(self) -> None:
        intent = Intent()
        intent.setClassName(self.context, SERVICE_CLASS)
        self.context.startService(intent)
