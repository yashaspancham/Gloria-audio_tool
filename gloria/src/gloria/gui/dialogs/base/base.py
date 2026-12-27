"""What all pop-ups share: a title, a message and up to three coloured buttons."""

import asyncio

import toga
from android.view import View
from com.google.android.material.dialog import MaterialAlertDialogBuilder

from gloria.gui.dialogs.base.base_functions import button_places
from gloria.gui.dialogs.base.base_methods import BaseDialogMethods, CancelListener
from gloria.gui.dialogs.base.base_styles import ButtonColor


class BaseDialog(BaseDialogMethods):
    def __init__(
        self,
        title: str,
        message: str | None,
        buttons: dict[str, ButtonColor],
        content: View | None = None,
    ) -> None:
        """Buttons are shown from left to right."""
        self.answer: asyncio.Future[str | None] = toga.App.app.loop.create_future()
        self.buttons = buttons
        self.places = button_places(list(buttons))
        builder = MaterialAlertDialogBuilder(toga.App.app._impl.native)
        builder.setTitle(title)
        if message is not None:
            builder.setMessage(message)
        if content is not None:
            builder.setView(content)
        self.native = builder.create()
        self.native.setOnCancelListener(CancelListener(self))
        self.add_buttons()
