"""Sizes and spacing for the header."""

from toga.style import Pack
from toga.style.pack import CENTER, ROW

HEADER = Pack(direction=ROW, align_items=CENTER, margin=(8, 8, 8, 16))
TITLE = Pack(flex=1, font_size=22, margin_left=4)
ICON = Pack(width=48, height=48, font_size=24, text_align=CENTER)
IMPORT_ICON = Pack(width=48, height=48, font_size=32, text_align=CENTER)
