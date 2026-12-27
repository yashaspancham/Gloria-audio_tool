"""Asks whether to import a folder or files."""

from gloria.gui import messages
from gloria.gui.dialogs.base.base import BaseDialog
from gloria.gui.dialogs.base.base_styles import ButtonColor


class ImportChoiceDialog(BaseDialog):
    def __init__(self) -> None:
        super().__init__(
            messages.SELECT,
            messages.IMPORT_CHOICE,
            {
                messages.FOLDER: ButtonColor.BLUE,
                messages.FILE: ButtonColor.BLUE,
                messages.CANCEL: ButtonColor.RED,
            },
        )
