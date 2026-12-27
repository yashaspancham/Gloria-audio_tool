"""Sizes and spacing for the home page."""

from toga.style import Pack
from toga.style.pack import CENTER, COLUMN

SCREEN = Pack(direction=COLUMN, flex=1)
EMPTY = Pack(direction=COLUMN, flex=1, justify_content=CENTER, align_items=CENTER)
HINT = Pack(font_size=18, text_align=CENTER)
