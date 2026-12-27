"""Temporary screen that tests background audio from Python."""

import toga

from gloria.gui import messages
from gloria.gui.screens.audio_test import audio_test_styles as styles
from gloria.gui.screens.audio_test.audio_test_methods import AudioTestMethods
from gloria.player.playback import Playback


class AudioTestScreen(toga.Box, AudioTestMethods):
    def __init__(self) -> None:
        super().__init__(style=styles.SCREEN)
        self.playback = Playback(on_playing_changed=self.show_playing)
        self.file_label = toga.Label(messages.NO_FILE_CHOSEN, style=styles.TEXT)
        self.status_label = toga.Label(messages.STATUS_PAUSED, style=styles.TEXT)
        self.play_button = toga.Button(
            messages.PLAY,
            on_press=self.toggle_playing,
            enabled=False,
            style=styles.BUTTON,
        )
        choose_button = toga.Button(
            messages.CHOOSE_AUDIO, on_press=self.choose_file, style=styles.BUTTON
        )
        self.add(choose_button, self.file_label, self.play_button, self.status_label)
