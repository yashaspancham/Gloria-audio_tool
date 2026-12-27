"""What happens when the user answers a pop-up."""

from __future__ import annotations

from typing import TYPE_CHECKING

from android.content import DialogInterface
from java import dynamic_proxy

from gloria.gui.dialogs.base.base_styles import style_button

if TYPE_CHECKING:
    from gloria.gui.dialogs.base.base import BaseDialog


class ButtonListener(dynamic_proxy(DialogInterface.OnClickListener)):
    def __init__(self, dialog: BaseDialogMethods, text: str) -> None:
        super().__init__()
        self.dialog = dialog
        self.text = text

    def onClick(self, _dialog: DialogInterface, _which: int) -> None:
        self.dialog.finish(self.text)


class CancelListener(dynamic_proxy(DialogInterface.OnCancelListener)):
    """The user tapped Back or outside the pop-up."""

    def __init__(self, dialog: BaseDialogMethods) -> None:
        super().__init__()
        self.dialog = dialog

    def onCancel(self, _dialog: DialogInterface) -> None:
        self.dialog.finish(None)


class BaseDialogMethods:
    def add_buttons(self: BaseDialog) -> None:
        for text, place in self.places.items():
            self.native.setButton(place, text, ButtonListener(self, text))

    async def ask(self: BaseDialog) -> str | None:
        """Show the pop-up and return the tapped button, or None if it was closed."""
        self.native.show()
        for text, place in self.places.items():
            style_button(self.native.getButton(place), self.buttons[text])
        return await self.answer

    def finish(self: BaseDialog, answer: str | None) -> None:
        if not self.answer.done():
            self.answer.set_result(answer)
