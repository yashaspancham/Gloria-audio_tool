"""What happens when the user taps something on the audio test screen."""

import toga

from gloria.gui.screens.audio_test.audio_test_functions import button_text, status_text
from gloria.importer.audio_picker import pick_audio


class AudioTestMethods:
    def choose_file(self, button: toga.Button) -> None:
        pick_audio(on_picked=self.play_file)

    def play_file(self, uri: str, name: str) -> None:
        self.file_label.text = name
        self.play_button.enabled = True
        self.playback.play_file(uri, name)

    def toggle_playing(self, button: toga.Button) -> None:
        self.playback.toggle()

    def show_playing(self, is_playing: bool) -> None:
        self.play_button.text = button_text(is_playing)
        self.status_label.text = status_text(is_playing)
