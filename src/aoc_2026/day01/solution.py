from collections import Counter
from collections.abc import Iterable
from pathlib import Path

from aoc_2026.utils.input import read_input


def solve_part_one(values: Iterable[int]) -> int:
    """Return the product of the three values with the highest frequencies."""
    counts = Counter(values)
    highest = sorted(counts, key=counts.get, reverse=True)[:3]
    return highest[0] * highest[1] * highest[2]


def solve_part_two(values: Iterable[int]) -> int:
    """Return the product of the three values with the lowest frequencies."""
    counts = Counter(values)
    lowest = sorted(counts, key=counts.get)[:3]
    return lowest[0] * lowest[1] * lowest[2]


def main(input_path: Path | None = None) -> None:
    path = input_path or Path(__file__).parent / "input.txt"
    values = [int(value) for value in read_input(path)]

    print(f"part one is: {solve_part_one(values)}")
    print(f"part two is: {solve_part_two(values)}")
