"""Runs Gloria in the emulator and updates it whenever the code is saved.

Run it with: python tools/dev.py
Stop it with: Ctrl+C
"""

import subprocess
import sys
import threading
import time
from pathlib import Path

from common import APP_FOLDER, briefcase_command, briefcase_environment

CODE_FOLDER = APP_FOLDER / "src"
APP_IS_OPEN = b"Following device log output"
CHECK_EVERY_SECONDS = 0.5


class AppRun:
    """One update of the app in the emulator.

    An older run ends by itself when a newer one replaces the app.
    """

    def __init__(self) -> None:
        self.app_is_open = False
        self.process = subprocess.Popen(
            briefcase_command("run", "android", "-u"),
            cwd=APP_FOLDER,
            env=briefcase_environment(),
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
        )
        threading.Thread(target=self._show_output, daemon=True).start()

    def is_busy(self) -> bool:
        return self.process.poll() is None and not self.app_is_open

    def _show_output(self) -> None:
        recent = b""
        while chunk := self.process.stdout.read1():
            sys.stdout.buffer.write(chunk)
            sys.stdout.buffer.flush()
            recent = (recent + chunk)[-2000:]
            if APP_IS_OPEN in recent:
                self.app_is_open = True


def code_state() -> dict[Path, int]:
    """When each code file was last saved."""
    state = {}
    for path in CODE_FOLDER.rglob("*"):
        if "__pycache__" in path.parts:
            continue
        try:
            if path.is_file():
                state[path] = path.stat().st_mtime_ns
        except FileNotFoundError:
            pass  # Editors can swap a file while saving; the next check sees it.
    return state


def wait_for_change(shown: dict[Path, int], run: AppRun) -> dict[Path, int]:
    """Wait until the code differs from what is shown and the last update is done."""
    while True:
        time.sleep(CHECK_EVERY_SECONDS)
        current = code_state()
        if current != shown and not run.is_busy():
            return current


def main() -> None:
    print("Starting Gloria. Save a file to update the app. Press Ctrl+C to stop.\n")
    try:
        shown = code_state()
        run = AppRun()
        while True:
            shown = wait_for_change(shown, run)
            print("\n--- Code changed, updating the app ---\n")
            run = AppRun()
    except KeyboardInterrupt:
        print("\nStopped. The emulator is still open.")


if __name__ == "__main__":
    main()
