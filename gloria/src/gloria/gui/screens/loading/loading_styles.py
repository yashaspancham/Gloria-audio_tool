"""Look of the loading screen."""

from __future__ import annotations

from typing import TYPE_CHECKING

from android.graphics import Color
from android.graphics.drawable import ColorDrawable
from android.os import Build
from android.view import Gravity, WindowManager
from android.widget import LinearLayout

from gloria.gui.android import to_pixels

if TYPE_CHECKING:
    from gloria.gui.screens.loading.loading import LoadingScreen

CIRCLE_SIZE = 96
TEXT_SIZE = 24
SPACE = 16
DARKNESS = 0.6
BLUR = 24
ANDROID_12 = 31


def style_loading(screen: LoadingScreen) -> None:
    screen.content.setOrientation(LinearLayout.VERTICAL)
    screen.content.setGravity(Gravity.CENTER)
    size = to_pixels(CIRCLE_SIZE)
    screen.circle.setLayoutParams(LinearLayout.LayoutParams(size, size))
    screen.text.setTextSize(TEXT_SIZE)
    screen.text.setTextColor(Color.WHITE)
    screen.text.setPadding(0, to_pixels(SPACE), 0, 0)
    _style_window(screen)


def _style_window(screen: LoadingScreen) -> None:
    window = screen.native.getWindow()
    window.setBackgroundDrawable(ColorDrawable(Color.TRANSPARENT))
    window.setDimAmount(DARKNESS)
    window.addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON)
    # Older phones cannot blur, so there the app behind is only darker.
    if Build.VERSION.SDK_INT >= ANDROID_12:
        window.addFlags(WindowManager.LayoutParams.FLAG_BLUR_BEHIND)
        window.getAttributes().setBlurBehindRadius(to_pixels(BLUR))
