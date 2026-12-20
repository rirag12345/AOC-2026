from collections.abc import Iterable
from pathlib import Path

from aoc_2026.utils.input import read_input_split_chars

WAYPOINTS = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}


def solve_part_one(colors: Iterable[str]) -> int:
    """Return the distance traveled through the repeating waypoint pattern."""
    current = "r"
    distance = 0

    for color in colors:
        if current == color:
            distance += len(WAYPOINTS)
        else:
            distance += (WAYPOINTS[color] - WAYPOINTS[current]) % len(WAYPOINTS)
        current = color

    return distance


def solve_part_two(colors: Iterable[str]) -> int:
    """Return the distance traveled through the repeating waypoint pattern."""

    current = "r"
    distance = 0
    count: dict[str, int] = {}

    for color in colors:
        if color in count:
            count[color] += 1
        else:
            count[color] = 1

    while sum(count.values()) > 0:
        max_distance = -1
        next_color = ""

        for color in count:
            if count[color] > 0:
                if color == current:
                    travel_distance = len(WAYPOINTS)
                else:
                    travel_distance = (WAYPOINTS[color] - WAYPOINTS[current]) % len(WAYPOINTS)

                if travel_distance > max_distance:
                    max_distance = travel_distance
                    next_color = color

        distance += max_distance
        count[next_color] -= 1
        current = next_color

    return distance


def main(input_path: Path | None = None) -> None:
    path = input_path or Path(__file__).parent / "input.txt"
    if not path.exists():
        path = Path(__file__).parent / "sample_input.txt"

    print(f"part one is: {solve_part_one(read_input_split_chars(path))}")
    print(f"part two is: {solve_part_two(read_input_split_chars(path))}")
