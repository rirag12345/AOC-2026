# Advent of Code 2026

A collection of Python solutions to the [Advent of Code 2026](https://adventofcode.com/2026) programming puzzles.

This repository documents my approach to solving algorithmic challenges with clean, readable code and practical problem-solving techniques.

## Progress

| Day | Challenge | Parts | Solution |
| --- | --- | --- | --- |
| [01](./01/) | Dusty Shed | 1 and 2 | [01.py](./01/01.py) |

## Day 1: Dusty Shed

The challenge requires analyzing a list of container IDs and multiplying the IDs with the highest and lowest frequencies.

- **Part 1:** Counts ID occurrences, identifies the three most frequent IDs, and calculates their product.
- **Part 2:** Applies the same frequency analysis to identify the three least frequent IDs.
- **Implementation:** Uses a dictionary-backed counter for efficient grouping and sorting to rank the results.

## Repository Structure

Each day is organized in its own directory:

- `problem.txt` — the complete puzzle description
- `input.txt` — the puzzle input used to calculate the answer
- `xx.py` — the Python implementation

## Technologies

- Python 3
- Standard library modules

Advent of Code puzzle descriptions and inputs are part of the original Advent of Code project created by Eric Wastl.
