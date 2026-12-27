"""Colours for pop-ups."""

from enum import Enum

from android.graphics import Color
from android.widget import Button

FADED = 0.4


class ButtonColor(Enum):
    BLUE = "#1565C0"
    RED = "#C62828"


def style_button(button: Button, color: ButtonColor) -> None:
    button.setBackgroundColor(Color.parseColor(color.value))
    button.setTextColor(Color.WHITE)


def enable_button(button: Button, is_enabled: bool) -> None:
    button.setEnabled(is_enabled)
    button.setAlpha(1.0 if is_enabled else FADED)
