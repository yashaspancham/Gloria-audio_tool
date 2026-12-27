"""Asks whether the user really wants to delete something."""

from gloria.gui import messages
from gloria.gui.dialogs.base.base import BaseDialog
from gloria.gui.dialogs.base.base_styles import ButtonColor


class ConfirmDeleteDialog(BaseDialog):
    def __init__(self, message: str) -> None:
        super().__init__(
            messages.ARE_YOU_SURE,
            message,
            {messages.DELETE: ButtonColor.RED, messages.NO: ButtonColor.BLUE},
        )

    async def is_confirmed(self) -> bool:
        return await self.ask() == messages.DELETE
