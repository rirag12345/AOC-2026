from pathlib import Path

def read_input(path: Path) -> list[int]:
    with open(path, "r") as file:
        return [int(x) for x in file]
