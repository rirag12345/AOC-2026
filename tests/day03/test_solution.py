import pytest

from aoc_2026.day03.solution import solve_part_one


def to_matrix(*rows: str) -> list[list[str]]:
    return [list(row) for row in rows]


@pytest.mark.parametrize(
    ("grid", "expected"),
    [
        (to_matrix("#...#", ".....", ".....", ".....", "#...#"), 1),
        (to_matrix(".#..#", ".....", ".....", ".#..#", "....."), 1),
        (to_matrix(".....", ".....", ".##..", ".##..", "....."), 1),
        (to_matrix("#.###", ".##.#", "##.##", ".#.#.", ".##.#"), 1),
        (to_matrix("#..#", ".##.", ".##.", "#..#"), 2),
        (to_matrix("#...#", ".....", "..#.#", ".....", "#.#.#"), 2),
        (to_matrix("#.#.#", ".....", "#.#.#", ".....", "#.#.#"), 5),
        (to_matrix("#####", "#####", "#####", "#####", "#####"), 30),
        (to_matrix("#.#", "...", "#.."), 0),
        (to_matrix("#####", "#####"), 4),
    ],
)
def test_solve_part_one(grid, expected):
    assert solve_part_one(grid) == expected
