"""Which files Gloria can play."""

from pathlib import Path

from gloria.importer.picked_file import PickedFile

SUPPORTED = {".mp3", ".m4a", ".m4b", ".aac", ".flac", ".ogg", ".opus", ".wav"}


def only_supported(files: list[PickedFile]) -> list[PickedFile]:
    return [file for file in files if Path(file.name).suffix.lower() in SUPPORTED]
