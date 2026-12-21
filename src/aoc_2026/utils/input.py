from pathlib import Path


def read_input(path: Path) -> list[str]:
    """Read a text file and return its non-empty lines."""
    return path.read_text(encoding="utf-8").splitlines()


def read_input_split_chars(path: Path) -> list[str]:
    """Read a text file and return every non-whitespace character."""
    text = path.read_text(encoding="utf-8")
    return [character for character in text if not character.isspace()]


def read_input_to_matrix(path: Path) -> list[list[str]]:
    """Read a text file and return its non-empty lines as a matrix."""
    file = path.read_text(encoding="utf-8")
    return [list(line) for line in file.splitlines() if line.strip()]
