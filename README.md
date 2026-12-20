# Advent of Code 2026

A collection of Python solutions to the [Advent of Code 2026](https://adventofcode.com/2026) programming puzzles.

This repository documents my approach to solving algorithmic challenges with clean, readable code and practical problem-solving techniques.

## Progress

| Day                         | Challenge            | Parts   | Solution                                        |
|-----------------------------|----------------------|---------|-------------------------------------------------|
| [01](./src/aoc_2026/day01/) | Dusty Shed           | 1 and 2 | [solution.py](./src/aoc_2026/day01/solution.py) |
| [02](./src/aoc_2026/day02/) | Fulminating Farmland | 1       | [solution.py](./src/aoc_2026/day02/solution.py) |

## Repository Structure

Each day is organized as a Python package under `src/aoc_2026/dayXX/`:

- `problem.txt` — the complete puzzle description
- `input.txt` — the puzzle input used to calculate the answer
- `solution.py` — testable puzzle logic
- `__main__.py` — direct module entry point

## Running solutions

Use the installed CLI:

```bash
uv run aoc-2026 1
uv run aoc-2026 2
```

Or run a day directly:

```bash
uv run python -m aoc_2026.day01
uv run python -m aoc_2026.day02
```

## Development

```bash
uv sync --group dev
uv run pytest
uv run ruff check .
uv run ruff format .
```

## Technologies

- Python 3
- Standard library modules

Advent of Code puzzle descriptions and inputs are part of the original Advent of Code project created by Eric Wastl.
