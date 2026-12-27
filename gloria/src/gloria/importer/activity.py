"""Opens another Android screen, such as a file picker, and waits for the answer."""

import toga
from android.app import Activity
from android.content import ContentResolver, Intent


async def open_and_wait(intent: Intent) -> Intent | None:
    """Return what the user picked, or None if they cancelled."""
    answer = toga.App.app.loop.create_future()

    def on_complete(result_code: int, data: Intent | None) -> None:
        answer.set_result(data if result_code == Activity.RESULT_OK else None)

    toga.App.app._impl.start_activity(intent, on_complete=on_complete)
    return await answer


def content_resolver() -> ContentResolver:
    """Android's way to read files that belong to other apps."""
    return toga.App.app._impl.native.getContentResolver()
