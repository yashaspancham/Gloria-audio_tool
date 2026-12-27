"""Asks for a new name for a group or file."""

import toga
from android.widget import EditText, LinearLayout, TextView

from gloria.gui import messages
from gloria.gui.dialogs.base.base import BaseDialog
from gloria.gui.dialogs.base.base_styles import ButtonColor
from gloria.gui.dialogs.rename import rename_styles as styles
from gloria.gui.dialogs.rename.rename_methods import RenameMethods


class RenameDialog(BaseDialog, RenameMethods):
    def __init__(self, old_name: str) -> None:
        activity = toga.App.app._impl.native
        self.label = TextView(activity)
        self.label.setText(messages.NEW_NAME)
        self.input = EditText(activity)
        self.input.setText(old_name)
        self.content = LinearLayout(activity)
        self.content.addView(self.label)
        self.content.addView(self.input)
        styles.style_content(self)
        super().__init__(
            messages.CHANGE_NAME.format(name=old_name),
            None,
            {messages.UPDATE: ButtonColor.BLUE, messages.CANCEL: ButtonColor.RED},
            content=self.content,
        )
