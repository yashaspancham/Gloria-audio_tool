"""The small menu of a group or file, with Delete and Edit."""

from collections.abc import Callable

import toga
from android.view import View
from android.widget import PopupMenu

from gloria.gui import messages
from gloria.gui.widgets.row_menu.row_menu_methods import MenuListener


def show_row_menu(
    icon: View, on_edit: Callable[[], None], on_delete: Callable[[], None]
) -> None:
    """Open the menu next to the icon that was tapped."""
    menu = PopupMenu(toga.App.app._impl.native, icon)
    menu.getMenu().add(messages.DELETE)
    menu.getMenu().add(messages.EDIT)
    actions = {messages.DELETE: on_delete, messages.EDIT: on_edit}
    menu.setOnMenuItemClickListener(MenuListener(actions))
    menu.show()
