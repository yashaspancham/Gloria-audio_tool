"""Keeps Gloria's own copies of the audio in the app's private storage."""

import os
import shutil
import uuid
from functools import cache
from pathlib import Path

import toga
from android.media import MediaMetadataRetriever
from android.net import Uri
from java.lang import RuntimeException

from gloria.database.files import all_stored_names
from gloria.database.models import NewFile
from gloria.importer.activity import content_resolver
from gloria.importer.picked_file import PickedFile

COPY_CHUNK = 1024 * 1024
# Left free, so that the phone and the database keep working after an import.
SPARE_SPACE = 50 * 1024 * 1024


def private_folder() -> Path:
    """Only Gloria can open this folder, and Android never backs it up online."""
    return Path(str(toga.App.app._impl.native.getNoBackupFilesDir()))


def audio_folder() -> Path:
    folder = private_folder() / "audio"
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def stored_path(stored_name: str) -> Path:
    return audio_folder() / stored_name


def has_space_for(files: list[PickedFile]) -> bool:
    needed = sum(file.size for file in files) + SPARE_SPACE
    return shutil.disk_usage(audio_folder()).free >= needed


def copy_files(files: list[PickedFile]) -> list[NewFile]:
    """Copy all the files, or none of them if one fails."""
    copies = []
    try:
        for file in files:
            stored_name = uuid.uuid4().hex + Path(file.name).suffix.lower()
            copies.append(NewFile(file.name, stored_name, 0))
            _copy(file.uri, stored_path(stored_name))
            copies[-1].duration_ms = _read_duration(stored_path(stored_name))
    except BaseException:
        delete_copies([copy.stored_name for copy in copies])
        raise
    return copies


def delete_copies(stored_names: list[str]) -> None:
    for stored_name in stored_names:
        stored_path(stored_name).unlink(missing_ok=True)


@cache
def delete_leftovers() -> None:
    """Remove copies from an import that was cut off, such as by a dead battery.

    The cache makes this run only once, so it never touches an import that is busy.
    """
    known = all_stored_names()
    delete_copies([p.name for p in audio_folder().iterdir() if p.name not in known])


def _copy(uri: str, target: Path) -> None:
    # Copying through the file descriptor is much faster than through Java.
    opened = content_resolver().openFileDescriptor(Uri.parse(uri), "r")
    with os.fdopen(opened.detachFd(), "rb") as source, target.open("wb") as copy:
        shutil.copyfileobj(source, copy, COPY_CHUNK)


def _read_duration(path: Path) -> int:
    retriever = MediaMetadataRetriever()
    try:
        retriever.setDataSource(str(path))
        duration = retriever.extractMetadata(
            MediaMetadataRetriever.METADATA_KEY_DURATION
        )
        return int(duration or 0)
    except RuntimeException as error:
        # Android could not read the file's details. It may still play.
        print(f"No duration for {path.name}: {error}")
        return 0
    finally:
        retriever.release()
