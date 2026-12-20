from pathlib import Path

from aoc_2026.utils import read_input


def solve_part_one(puzzle_input):
    pass


def main():
    path = Path(__file__).parent / "input.txt"
    if not path.exists():
        path = Path(__file__).parent / "sample_input.txt"

    print(f"part one is: {solve_part_one(read_input(path))}")
