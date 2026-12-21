from pathlib import Path

from aoc_2026.utils.input import read_input_to_matrix


def solve_part_one(puzzle_input: list[list[str]]) -> int:
    """Solve part one."""

    # print the input
    for i, row in enumerate(puzzle_input):
        for j, col in enumerate(row):
            print(f"{puzzle_input[i][j]}", end="")
        print("")

    count = 0
    for i, row in enumerate(puzzle_input):

        for j, col in enumerate(row):
            if puzzle_input[i][j] != "#":
                continue

            for offset in range(1, len(row)):
                if i + offset >= len(puzzle_input) or j + offset >= len(row):
                    break

                is_square = puzzle_input[i][j + offset] == "#" and puzzle_input[i + offset][j] == "#" and \
                            puzzle_input[i + offset][j + offset] == "#"

                if is_square:
                    count += 1

    return count


def main():
    path = Path(__file__).parent / "input.txt"
    if not path.exists():
        path = Path(__file__).parent / "sample_input.txt"

    print(f"part one is: {solve_part_one(read_input_to_matrix(path))}")
