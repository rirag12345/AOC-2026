from pathlib import Path


def read_input(path: Path) -> list[str]:
    """Read the text from the given file"""
    with open(path, "r") as file:
        return [x for x in file]


def read_input_split_chars(path: Path) -> list[str]:
    """Read the text from the given file and split into seperate characters (ignoring whitespaces)"""
    with open(path, "r") as file:
        return [c for c in file.read() if not c.isspace()]
