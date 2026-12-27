"""Finds the project's own copy of Briefcase, for the other tools."""

import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
APP_FOLDER = ROOT / "gloria"


def briefcase_command(*arguments: str) -> list[str]:
    folder, name = ("Scripts", "briefcase.exe") if os.name == "nt" else ("bin", "briefcase")
    program = ROOT / ".venv" / folder / name
    if not program.exists():
        sys.exit("Briefcase is not installed. Follow the development setup in README.md.")
    return [str(program), *arguments]


def briefcase_environment() -> dict[str, str]:
    return {**os.environ, "PYTHONUTF8": "1", "PYTHONUNBUFFERED": "1"}
