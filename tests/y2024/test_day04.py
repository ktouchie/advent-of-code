import pytest

from aoc.paths import read_example
from aoc.utils import lines
from aoc.y2024.day04_part1 import check_word_in_direction

grid = [
    "MMMSXXMASM",
    "MSAMXMSMSA",
    "AMXSXMAAMM",
    "MSAMASMSMX",
    "XMASAMXAMM",
    "XXAMMXXAMA",
    "SMSMSASXSS",
    "SAXAMASAAA",
    "MAMMMXMMMM",
    "MXMXAXMASX",
]


class TestDay04:

    def test_parse_lists(self):
        data = read_example(2024, 4)
        assert lines(data) == grid

    @pytest.mark.parametrize(
        "row, col, row_delta, col_delta, word, expected",
        [
            (1, 4, 0, 1, "XMAS", False),
            (1, 4, 1, 0, "XMAS", False),
            (1, 4, 1, 1, "XMAS", False),
            (1, 4, 1, -1, "XMAS", False),
            (1, 4, -1, 1, "XMAS", False),
            (1, 4, -1, -1, "XMAS", False),
            (1, 4, 0, -1, "XMAS", True),
            (1, 4, -1, 0, "XMAS", False),
        ],
    )
    def test_check_word_in_direction(
        self, row, col, row_delta, col_delta, word, expected
    ):
        assert (
            check_word_in_direction(row, col, row_delta, col_delta, word, grid)
            == expected
        )
