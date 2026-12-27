"""Plays audio with Android's Media3 player."""

from __future__ import annotations

from collections.abc import Callable
from functools import cache
from pathlib import Path

import toga
from android.app import PendingIntent
from android.content import Intent
from android.net import Uri
from androidx.media3.common import AudioAttributes, C, MediaItem, MediaMetadata
from androidx.media3.common.util import Util
from androidx.media3.exoplayer import ExoPlayer
from androidx.media3.exoplayer.source import DefaultMediaSourceFactory
from androidx.media3.extractor import DefaultExtractorsFactory
from androidx.media3.session import MediaSession
from java.io import File
from java.util import ArrayList

from gloria.database.models import AudioFile
from gloria.player.playback_service import SERVICE_CLASS, share_session
from gloria.player.playing_listener import PlayingListener


@cache
def shared_playback(audio_folder: Path) -> Playback:
    """The app's only player.

    Android can build the screen again while audio plays, such as when dark mode
    turns on. The new screen then has to use the same player.
    """
    return Playback(audio_folder)


class Playback:
    """Plays one group at a time. Next and previous stay inside that group."""

    def __init__(self, audio_folder: Path) -> None:
        self.audio_folder = audio_folder
        self.group_id: int | None = None
        # The screen replaces these two to follow what happens.
        self.on_changed: Callable[[], None] = lambda: None
        self.on_error: Callable[[str], None] = lambda file_name: None
        self.context = toga.App.app._impl.native.getApplicationContext()
        self.player = self._create_player()
        self.listener = PlayingListener(
            lambda: self.on_changed(), self._skip_broken_file
        )
        self.player.addListener(self.listener)
        share_session(
            MediaSession.Builder(self.context, self.player)
            .setSessionActivity(self._open_app())
            .build()
        )

    @property
    def file_id(self) -> int | None:
        """The file that is loaded, playing or paused."""
        item = self.player.getCurrentMediaItem()
        return None if item is None else int(item.mediaId)

    @property
    def file_name(self) -> str:
        return str(self.player.getMediaMetadata().title or "")

    @property
    def position_ms(self) -> int:
        return max(0, self.player.getCurrentPosition())

    @property
    def duration_ms(self) -> int:
        """0 until Android has read the file."""
        return max(0, self.player.getDuration())

    @property
    def is_playing(self) -> bool:
        """Whether to show a pause button."""
        return not Util.shouldShowPlayButton(self.player)

    def play(self, files: list[AudioFile], start: AudioFile) -> None:
        """Play the start file, with the other files of its group around it."""
        self._start_service()
        self.group_id = start.group_id
        # All at once: adding files one by one is slow for a big group.
        items = ArrayList()
        for file in files:
            items.add(self._media_item(file))
        self.player.setMediaItems(items, files.index(start), 0)
        self.player.prepare()
        self.player.play()

    def toggle(self) -> None:
        """Play or pause. After the last file has ended, it plays again."""
        Util.handlePlayPauseButtonAction(self.player)

    def next(self) -> None:
        self.player.seekToNext()

    def previous(self) -> None:
        """Go to the previous file, or first back to the start of this one."""
        self.player.seekToPrevious()

    def seek(self, position_ms: int) -> None:
        self.player.seekTo(position_ms)

    def add_new_files(self, group_id: int, files: list[AudioFile]) -> None:
        """Files that were just imported also play, if their group is playing."""
        if group_id == self.group_id:
            loaded = set(self._loaded_ids())
            for file in files:
                if file.id not in loaded:
                    self.player.addMediaItem(self._media_item(file))

    def rename_file(self, file_id: int, name: str) -> None:
        """Also show the new name in the notification."""
        if file_id in self._loaded_ids():
            place = self._loaded_ids().index(file_id)
            details = MediaMetadata.Builder().setTitle(name).build()
            item = self.player.getMediaItemAt(place).buildUpon()
            self.player.replaceMediaItem(place, item.setMediaMetadata(details).build())

    def remove_file(self, file_id: int) -> None:
        """Stop if this file is loaded in the player bar, or else just skip it later."""
        if file_id == self.file_id:
            self.stop()
        elif file_id in self._loaded_ids():
            self.player.removeMediaItem(self._loaded_ids().index(file_id))

    def stop_group(self, group_id: int) -> None:
        if group_id == self.group_id:
            self.stop()

    def stop(self) -> None:
        self.player.stop()
        self.player.clearMediaItems()
        self.group_id = None

    def _skip_broken_file(self) -> None:
        """One bad file should not stop the rest of the group."""
        self.on_error(self.file_name)
        if self.player.hasNextMediaItem():
            self.player.seekToNextMediaItem()
            self.player.prepare()

    def _loaded_ids(self) -> list[int]:
        count = self.player.getMediaItemCount()
        return [int(self.player.getMediaItemAt(i).mediaId) for i in range(count)]

    def _media_item(self, file: AudioFile) -> MediaItem:
        path = str(self.audio_folder / file.stored_name)
        return (
            MediaItem.Builder()
            .setMediaId(str(file.id))
            .setUri(Uri.fromFile(File(path)))
            .setMediaMetadata(MediaMetadata.Builder().setTitle(file.name).build())
            .build()
        )

    def _create_player(self) -> ExoPlayer:
        attributes = (
            AudioAttributes.Builder()
            .setUsage(C.USAGE_MEDIA)
            .setContentType(C.AUDIO_CONTENT_TYPE_MUSIC)
            .build()
        )
        # AAC and some MP3 files have no index, so seeking has to estimate.
        extractors = DefaultExtractorsFactory().setConstantBitrateSeekingEnabled(True)
        # True makes Media3 pause for calls and resume afterwards.
        return (
            ExoPlayer.Builder(self.context)
            .setMediaSourceFactory(
                DefaultMediaSourceFactory(self.context, extractors)
            )
            .setAudioAttributes(attributes, True)
            .setHandleAudioBecomingNoisy(True)
            .setWakeMode(C.WAKE_MODE_LOCAL)
            .build()
        )

    def _open_app(self) -> PendingIntent:
        """What tapping the notification does."""
        package = self.context.getPackageName()
        intent = self.context.getPackageManager().getLaunchIntentForPackage(package)
        return PendingIntent.getActivity(
            self.context, 0, intent, PendingIntent.FLAG_IMMUTABLE
        )

    def _start_service(self) -> None:
        intent = Intent()
        intent.setClassName(self.context, SERVICE_CLASS)
        self.context.startService(intent)
