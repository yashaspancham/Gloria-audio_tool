"""What happens while the user types a new name."""

from __future__ import annotations

from typing import TYPE_CHECKING

from android.text import Editable, TextWatcher
from android.view import WindowManager
from java import dynamic_proxy
from java.lang import CharSequence

from gloria.gui import messages
from gloria.gui.dialogs.base.base_styles import enable_button

if TYPE_CHECKING:
    from gloria.gui.dialogs.rename.rename import RenameDialog


class NameWatcher(dynamic_proxy(TextWatcher)):
    """Turns Update off while the name is empty."""

    def __init__(self, dialog: RenameDialog) -> None:
        super().__init__()
        self.dialog = dialog

    def afterTextChanged(self, text: Editable) -> None:
        button = self.dialog.native.getButton(self.dialog.places[messages.UPDATE])
        enable_button(button, bool(self.dialog.typed_name()))

    def beforeTextChanged(
        self, text: CharSequence, start: int, count: int, after: int
    ) -> None:
        """Not needed."""

    def onTextChanged(
        self, text: CharSequence, start: int, before: int, count: int
    ) -> None:
        """Not needed."""


class RenameMethods:
    async def ask_name(self: RenameDialog) -> str | None:
        """Return the new name, or None if the user cancelled."""
        self.input.addTextChangedListener(NameWatcher(self))
        self.input.requestFocus()
        self.input.setSelection(self.input.length())
        self.native.getWindow().setSoftInputMode(
            WindowManager.LayoutParams.SOFT_INPUT_STATE_ALWAYS_VISIBLE
        )
        if await self.ask() != messages.UPDATE:
            return None
        return self.typed_name()

    def typed_name(self: RenameDialog) -> str:
        return str(self.input.getText()).strip()
