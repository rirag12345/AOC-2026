from pathlib import Path


def read_input(path: Path) -> list[str]:
    with open(path, "r") as file:
        return [x for x in file]
