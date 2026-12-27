"""What the database gives back to the rest of the app."""

from dataclasses import dataclass


@dataclass
class AudioGroup:
    id: int
    name: str
    duration_ms: int


@dataclass
class AudioFile:
    id: int
    group_id: int
    name: str
    stored_name: str
    duration_ms: int


@dataclass
class NewFile:
    """A file that has been copied into the app but is not in the database yet."""

    name: str
    stored_name: str
    duration_ms: int
