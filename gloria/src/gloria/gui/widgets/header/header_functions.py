"""Small helpers for the header."""

LONGEST_TITLE = 22


def shorten_title(title: str) -> str:
    """Keep the title on one line, so the import button stays on the screen."""
    if len(title) <= LONGEST_TITLE:
        return title
    return title[: LONGEST_TITLE - 1].rstrip() + "…"
