"""The parts of the screen that need Android directly, because Toga lacks them."""

from collections.abc import Callable

import toga
from android.view import Gravity, View
from androidx.lifecycle import Lifecycle
from java import dynamic_proxy

ICON_LIFT = 5


class TapListener(dynamic_proxy(View.OnClickListener)):
    def __init__(self, action: Callable[[], None]) -> None:
        super().__init__()
        self.action = action

    def onClick(self, view: View) -> None:
        self.action()


def make_icon_button(
    label: toga.Label, action: Callable[[], None], description: str
) -> None:
    """Make a label react to taps. Screen readers read the description."""
    native = label._impl.native
    native.setGravity(Gravity.CENTER)
    # Symbols such as + sit low in their line, so push them up to the middle.
    native.setTranslationY(-to_pixels(ICON_LIFT))
    native.setContentDescription(description)
    native.setOnClickListener(TapListener(action))


def set_back_action(action: Callable[[], None]) -> None:
    """Set what Android's Back button does."""
    app = toga.App.app._impl
    app.android_handleOnBackPressed = action
    app.back_callback.setEnabled(True)


def send_to_background() -> None:
    """Leave the app without closing it, so audio can keep playing."""
    toga.App.app._impl.native.moveTaskToBack(True)


def to_pixels(size: int) -> int:
    """Turn a size that looks the same on every phone into this phone's pixels."""
    metrics = toga.App.app._impl.native.getResources().getDisplayMetrics()
    return round(size * metrics.density)


def app_is_visible() -> bool:
    """False while the screen is off or another app is in front."""
    state = toga.App.app._impl.native.getLifecycle().getCurrentState()
    return state.isAtLeast(Lifecycle.State.STARTED)
