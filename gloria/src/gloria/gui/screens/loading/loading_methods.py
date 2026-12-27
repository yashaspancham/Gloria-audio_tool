"""Shows and hides the loading screen."""

from __future__ import annotations

from types import TracebackType
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from gloria.gui.screens.loading.loading import LoadingScreen


class LoadingMethods:
    """Use it as "with LoadingScreen():", so it always closes, also after an error."""

    def __enter__(self: LoadingScreen) -> None:
        self.native.show()

    def __exit__(
        self: LoadingScreen,
        error_type: type[BaseException] | None,
        error: BaseException | None,
        trace: TracebackType | None,
    ) -> None:
        self.native.dismiss()
