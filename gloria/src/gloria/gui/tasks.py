"""Runs work that has to wait for something, such as a pop-up or a file picker."""

import asyncio
import traceback
from collections.abc import Coroutine

import toga

# Python can drop a task that nothing refers to, so keep them here until they end.
_running: set[asyncio.Task] = set()


def start_task(work: Coroutine) -> None:
    task = toga.App.app.loop.create_task(work)
    _running.add(task)
    task.add_done_callback(_finish)


def _finish(task: asyncio.Task) -> None:
    _running.discard(task)
    if not task.cancelled() and task.exception() is not None:
        traceback.print_exception(task.exception())
