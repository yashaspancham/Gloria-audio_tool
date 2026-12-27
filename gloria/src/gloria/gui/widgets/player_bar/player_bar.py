"""The controls at the bottom: play, previous, next, the time and a seek bar."""

import toga
from android.view import ViewGroup
from android.widget import ImageView, LinearLayout, SeekBar, TextView

from gloria.gui.icons import NEXT, PREVIOUS
from gloria.gui.widgets.player_bar import player_bar_styles as styles
from gloria.gui.widgets.player_bar.player_bar_methods import PlayerBarMethods, Ticker
from gloria.player.playback import Playback


class PlayerBar(toga.Box, PlayerBarMethods):
    def __init__(self, playback: Playback) -> None:
        super().__init__(style=styles.BAR)
        self.playback = playback
        self.is_seeking = False
        self.is_ticking = False
        self.ticker = Ticker(self)
        context = self._impl.native.getContext()
        self.play_icon = ImageView(context)
        self.previous_icon = ImageView(context)
        self.previous_icon.setImageResource(PREVIOUS)
        self.name = TextView(context)
        self.next_icon = ImageView(context)
        self.next_icon.setImageResource(NEXT)
        self.time = TextView(context)
        self.seek_bar = SeekBar(context)

        self.top_row = LinearLayout(context)
        for view in (self.play_icon, self.previous_icon, self.name, self.next_icon):
            self.top_row.addView(view)
        self.bottom_row = LinearLayout(context)
        self.bottom_row.addView(self.time)
        self.bottom_row.addView(self.seek_bar)
        self.content = LinearLayout(context)
        self.content.addView(self.top_row)
        self.content.addView(self.bottom_row)
        fill = ViewGroup.LayoutParams.MATCH_PARENT
        self._impl.native.addView(self.content, fill, fill)
        styles.style_bar(self)
        self.connect_taps()
