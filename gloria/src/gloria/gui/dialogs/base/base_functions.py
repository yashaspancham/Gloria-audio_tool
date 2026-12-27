"""Small helpers for pop-ups."""

from android.content import DialogInterface


def button_places(texts: list[str]) -> dict[str, int]:
    """Match each button to Android's three places, keeping the order on screen."""
    left_to_right = [
        DialogInterface.BUTTON_NEUTRAL,
        DialogInterface.BUTTON_NEGATIVE,
        DialogInterface.BUTTON_POSITIVE,
    ]
    return dict(zip(texts, left_to_right[-len(texts) :], strict=True))
