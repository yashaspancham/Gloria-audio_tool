"""A short message at the bottom of the screen: green for success, red for errors."""

import toga
from android import R
from com.google.android.material.snackbar import Snackbar

from gloria.gui.toasts.message_toast import message_toast_styles as styles


def show_success(text: str) -> None:
    _show(text, styles.GREEN)


def show_error(text: str) -> None:
    _show(text, styles.RED)


def _show(text: str, color: str) -> None:
    # Android's own toasts cannot be coloured, so this uses a snackbar.
    screen = toga.App.app._impl.native.findViewById(R.id.content)
    snackbar = Snackbar.make(screen, text, Snackbar.LENGTH_LONG)
    styles.style_toast(snackbar, color)
    snackbar.show()
