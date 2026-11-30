"""Advent of Code 2024, day 3: https://adventofcode.com/2024/day/3"""

import re

mul_pattern = r"(?:mul(\(\d{1,3}\,\d{1,3}\)))"


def part1(data: str) -> int:
    return get_sum_of_match_products(parse_matches(data))


def parse_matches(data: str) -> list[str]:
    # Return a list of regex matches, e.g. "(2,4)"
    return re.findall(mul_pattern, data)


def get_sum_of_match_products(mul_matches: list[str]) -> int:
    # Get lists from matches and calculate the product
    return sum(mul(match[1:-1].split(",")) for match in mul_matches)


def mul(match_list: list[str]) -> int:
    return int(match_list[0]) * int(match_list[1])
