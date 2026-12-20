from aoc_2026.utils.input import read_input, read_input_split_chars


def test_read_input(tmp_path) -> None:
    input_path = tmp_path / "input.txt"
    input_path.write_text("first\nsecond\n", encoding="utf-8")

    assert read_input(input_path) == ["first", "second"]


def test_read_input_split_chars(tmp_path) -> None:
    input_path = tmp_path / "input.txt"
    input_path.write_text("r o\nv", encoding="utf-8")

    assert read_input_split_chars(input_path) == ["r", "o", "v"]
