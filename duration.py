import re

_PATTERN = re.compile(
    r"(?:([0-9]+)h)? *(?:([0-9]+)m)? *(?:([0-9]+)s)?",
    re.IGNORECASE | re.ASCII,
)


def parse_duration(text: str) -> int:
    """Turn a written duration such as "1h30m" into seconds."""
    stripped = text.strip()
    match = _PATTERN.fullmatch(stripped) if stripped else None
    if match is None:
        raise ValueError("invalid duration: " + repr(text))
    hours, minutes, seconds = (int(part) if part else 0 for part in match.groups())
    return hours * 3600 + minutes * 60 + seconds
