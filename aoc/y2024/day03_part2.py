"""Advent of Code 2024, day 3: https://adventofcode.com/2024/day/3"""

import re

from aoc.y2024.day03_part1 import get_sum_of_match_products, mul_pattern

command_pattern = r"(do\(\)|don't\(\)|mul\(\d{1,3},\d{1,3}\))"


def part2(data: str) -> int:
    return get_sum_of_match_products(parse_matches(data))


def parse_matches(data: str) -> list[str]:
    # Return the regex matches for mul commands that are enabled
    # Track whether mul is enabled
    mul_enabled = True
    mul_matches = []

    for match in re.finditer(command_pattern, data):
        if match.group() == "do()":
            mul_enabled = True
        elif match.group() == "don't()":
            mul_enabled = False
        elif match.group().startswith("mul") and mul_enabled:
            mul_matches += re.findall(mul_pattern, match.group())

    return mul_matches
