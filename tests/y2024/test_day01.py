import pytest

from aoc.paths import read_example
from aoc.y2024.day01 import (
    _count_occurrences,
    calculate_differences_sum,
    calculate_similarity_score,
)


class TestDay01:

    def test_calculate_differences_sum(self):
        data = read_example(2024, 1)
        _, _, differences_sum = calculate_differences_sum(data)
        assert differences_sum == 11

    @pytest.mark.parametrize(
        "sorted_column, expected_output",
        [
            ([1, 2, 3, 3, 3, 4], {1: 1, 2: 1, 3: 3, 4: 1}),
            ([3, 3, 3, 4, 5, 9], {3: 3, 4: 1, 5: 1, 9: 1}),
        ],
    )
    def test_count_occurrences(self, sorted_column, expected_output):
        assert _count_occurrences(sorted_column) == expected_output

    def test_calculate_similarity_score(self):
        sorted_col1 = [1, 2, 3, 3, 3, 4]
        sorted_col2 = [3, 3, 3, 4, 5, 9]
        assert calculate_similarity_score(sorted_col1, sorted_col2) == 31
