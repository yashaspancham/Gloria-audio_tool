"""Covers the whole app during an import, so nothing behind it can be tapped."""

import toga
from android.app import Dialog
from android.widget import LinearLayout, ProgressBar, TextView

from gloria.gui import messages
from gloria.gui.screens.loading import loading_styles as styles
from gloria.gui.screens.loading.loading_methods import LoadingMethods


class LoadingScreen(LoadingMethods):
    def __init__(self) -> None:
        activity = toga.App.app._impl.native
        self.circle = ProgressBar(activity)
        self.text = TextView(activity)
        self.text.setText(messages.IMPORTING)
        self.content = LinearLayout(activity)
        self.content.addView(self.circle)
        self.content.addView(self.text)
        self.native = Dialog(activity)
        self.native.setContentView(self.content)
        # An import cannot be cancelled, so Back does nothing.
        self.native.setCancelable(False)
        styles.style_loading(self)
