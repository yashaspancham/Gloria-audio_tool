"""A file or folder the user picked, before it is copied into the app."""

from dataclasses import dataclass


@dataclass
class PickedFile:
    uri: str
    name: str
    size: int


@dataclass
class PickedFolder:
    name: str
    files: list[PickedFile]
