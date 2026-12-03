from pathlib import Path
from aoc_2026.utils import read_input


def main():
    solve_part_one()


def solve_part_one() -> int:
    input = read_input(Path(__file__).parent / "sample_input.txt")
    waypoints  = ["r","o", "y", "g", "b", "v"]
    # waypoints = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
    distance = 0
    
    # We can assume that we always start on "r", which would be waypoints[0]
    currentWaypoint= waypoints[0]
    for index, value in enumerate(input):
        start = index
        
        if value == waypoints:
            end = index
            distance += end - start
    


if __name__ == "__main__":
    main()
