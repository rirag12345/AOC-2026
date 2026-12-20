from aoc_2026.day01.solution import solve_part_one, solve_part_two


def test_part_one_returns_product_of_most_frequent_values() -> None:
    values = [10, 10, 20, 20, 20, 30]

    assert solve_part_one(values) == 6000


def test_part_two_returns_product_of_least_frequent_values() -> None:
    values = [10, 10, 20, 20, 20, 30]

    assert solve_part_two(values) == 6000
