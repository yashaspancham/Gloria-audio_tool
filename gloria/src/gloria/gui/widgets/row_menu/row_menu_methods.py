"""What happens when the user picks something from the menu."""

from collections.abc import Callable

from android.view import MenuItem
from android.widget import PopupMenu
from java import dynamic_proxy


class MenuListener(dynamic_proxy(PopupMenu.OnMenuItemClickListener)):
    def __init__(self, actions: dict[str, Callable[[], None]]) -> None:
        super().__init__()
        self.actions = actions

    def onMenuItemClick(self, item: MenuItem) -> bool:
        self.actions[str(item.getTitle())]()
        return True
