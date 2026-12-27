"""Colours and size for toasts."""

from android.graphics import Color
from com.google.android.material.snackbar import Snackbar

GREEN = "#2E7D32"
RED = "#C62828"
MOST_LINES = 5


def style_toast(snackbar: Snackbar, color: str) -> None:
    snackbar.setBackgroundTint(Color.parseColor(color))
    snackbar.setTextColor(Color.WHITE)
    snackbar.setTextMaxLines(MOST_LINES)
