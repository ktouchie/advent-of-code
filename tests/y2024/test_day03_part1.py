from aoc.paths import read_example
from aoc.y2024.day03_part1 import get_sum_of_match_products, mul, parse_matches


class TestDay03Part1:

    def test_parse_matches(self):
        data = read_example(2024, 3)
        assert parse_matches(data) == [
            "(2,4)",
            "(5,5)",
            "(11,8)",
            "(8,5)",
        ]

    def test_get_sum_of_match_products(self):
        assert get_sum_of_match_products(["(2,4)", "(5,5)", "(11,8)", "(8,5)"]) == 161

    def test_mul(self):
        assert mul(["2", "4"]) == 8
        assert mul(["5", "5"]) == 25
        assert mul(["11", "8"]) == 88
        assert mul(["8", "5"]) == 40
