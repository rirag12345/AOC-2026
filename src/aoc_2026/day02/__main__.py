from aoc_2026.utils.input import read_input_split_chars
from pathlib import Path


def main():
    print(f"part one is: {solve_part_one()}")


def solve_part_one() -> int:
    input = read_input_split_chars(Path(__file__).parent / "input.txt")
    waypoints = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
    
    # We can assume that we always start on "r"
    current = "r"
    distance = 0
    for value in input:
        if current == value:
            distance += len(waypoints)
            continue

        distance += (waypoints[value] - waypoints[current]) % len(waypoints)
        current = value

    return distance


if __name__ == "__main__":
    main()
