from aoc.paths import read_example
from aoc.y2024.day03_part2 import parse_matches


class TestDay03Part2:

    def test_parse_matches(self):
        data = read_example(2024, 3, 2)
        assert parse_matches(data) == [
            "(2,4)",
            "(8,5)",
        ]
