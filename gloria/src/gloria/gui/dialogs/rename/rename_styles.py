"""Sizes and spacing for the rename pop-up."""

from __future__ import annotations

from typing import TYPE_CHECKING

from android.view import Gravity
from android.widget import LinearLayout

from gloria.gui.android import to_pixels

if TYPE_CHECKING:
    from gloria.gui.dialogs.rename.rename import RenameDialog

SIDE_SPACE = 24
TEXT_SIZE = 16


def style_content(dialog: RenameDialog) -> None:
    space = to_pixels(SIDE_SPACE)
    dialog.content.setGravity(Gravity.CENTER_VERTICAL)
    dialog.content.setPadding(space, 0, space, 0)
    dialog.label.setTextSize(TEXT_SIZE)
    dialog.input.setTextSize(TEXT_SIZE)
    dialog.input.setSingleLine(True)
    dialog.input.setLayoutParams(
        LinearLayout.LayoutParams(0, LinearLayout.LayoutParams.WRAP_CONTENT, 1.0)
    )
