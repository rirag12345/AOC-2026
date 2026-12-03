from pathlib import Path
from collections import defaultdict
from aoc_2026.utils.input import read_input


def main():
    print(f"part one is: {solve_part_one()}")
    print(f"part two is: {solve_part_two()}")


def solve_part_one() -> int:
    """Return the product of the three most frequent values.

    Counts occurrences in a dictionary and sorts the keys by their count.
    """

    values = [int(value) for value in read_input(Path(__file__).parent / "input.txt")]
    counts: defaultdict[int, int] = defaultdict(int)
    result = 1

    for x in values:
        counts[x] += 1

    # Using a min-heap here would probably be more efficient, however for inputs this small it is not worth the effort
    largest_three: list[int] = sorted(counts, key=lambda k: counts[k], reverse=True)[:3]

    for y in largest_three:
        result *= y

    return result


def solve_part_two() -> int:
    """Return the product of the three least frequent values.
    Counts occurrences in a dictionary and sorts the keys by their count.
    """
    values = [int(value) for value in read_input(Path(__file__).parent / "input.txt")]
    counts: defaultdict[int, int] = defaultdict(int)
    result = 1

    for x in values:
        counts[x] += 1

    # This is almost identical to the solution of part one, but since we are looking for the smallest values we don't need to reverse the list
    largest_three: list[int] = sorted(counts, key=lambda k: counts[k], reverse=False)[
        :3
    ]

    for y in largest_three:
        result *= y

    return result


if __name__ == "__main__":
    main()
