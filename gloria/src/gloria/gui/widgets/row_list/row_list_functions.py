"""Small helpers for rows."""


def format_time(milliseconds: int) -> str:
    """Show a length as h:m:s, such as 1:02:03."""
    seconds = milliseconds // 1000
    return f"{seconds // 3600}:{seconds // 60 % 60:02}:{seconds % 60:02}"
