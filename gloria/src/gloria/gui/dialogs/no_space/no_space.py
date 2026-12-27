"""Tells the user that the files do not fit on the phone."""

from gloria.gui import messages
from gloria.gui.dialogs.base.base import BaseDialog
from gloria.gui.dialogs.base.base_styles import ButtonColor


class NoSpaceDialog(BaseDialog):
    def __init__(self) -> None:
        super().__init__(
            messages.NO_SPACE,
            messages.NO_SPACE_DETAILS,
            {messages.OK: ButtonColor.BLUE},
        )
