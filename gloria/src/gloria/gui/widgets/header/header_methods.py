"""What happens when the user taps something in the header."""

from collections.abc import Callable

from gloria.gui import messages
from gloria.gui.android import make_icon_button


class HeaderMethods:
    def connect_taps(
        self, on_import: Callable[[], None], on_back: Callable[[], None] | None
    ) -> None:
        make_icon_button(self.import_icon, on_import, messages.IMPORT)
        if on_back is not None:
            make_icon_button(self.back_icon, on_back, messages.BACK)
