from pathlib import Path


def read_input(path: Path) -> list[str]:
    """Read a text file and return its non-empty lines."""
    return path.read_text(encoding="utf-8").splitlines()


def read_input_split_chars(path: Path) -> list[str]:
    """Read a text file and return every non-whitespace character."""
    text = path.read_text(encoding="utf-8")
    return [character for character in text if not character.isspace()]
