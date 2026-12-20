import argparse
from importlib import import_module
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser(description="Run Advent of Code 2026 solutions")
    parser.add_argument("day", type=int, choices=range(1, 26), metavar="DAY")
    parser.add_argument(
        "--input",
        type=Path,
        help="optional puzzle input file (otherwise the day package selects its input)",
    )
    parser.add_argument(
        "--sample",
        action="store_true",
        help="use sample_input.txt from the selected day",
    )
    args = parser.parse_args()

    if args.input and args.sample:
        parser.error("--input and --sample cannot be used together")

    day_module = import_module(f"aoc_2026.day{args.day:02}.solution")

    if args.sample:
        day_module.main(Path(day_module.__file__).parent / "sample_input.txt")
    else:
        day_module.main(args.input)
