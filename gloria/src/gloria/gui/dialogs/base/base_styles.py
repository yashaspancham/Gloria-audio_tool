"""Colours for pop-ups."""

from enum import Enum

from android.graphics import Color
from android.widget import Button


class ButtonColor(Enum):
    BLUE = "#1565C0"
    RED = "#C62828"


def style_button(button: Button, color: ButtonColor) -> None:
    button.setBackgroundColor(Color.parseColor(color.value))
    button.setTextColor(Color.WHITE)
