"""Advent of Code 2025, day 2: https://adventofcode.com/2025/day/2"""

import re

from aoc.utils import lines


def part1(data: str) -> int:
    return sum_invalid_ids(lines(data))


def part2(data: str) -> int:
    return sum_invalid_ids(lines(data), True)


def parse_data(lines: list[str]) -> list[tuple[int, int]]:
    id_ranges = []
    for id_range in lines[0].split(","):
        start, limit = id_range.split("-")
        id_ranges.append((int(start), int(limit)))
    return id_ranges


def check_ids(id_ranges: list[tuple[int, int]], pt2: bool = False) -> list[int]:
    invalid_ids = []
    for start, limit in id_ranges:
        for id in range(start, limit + 1):
            if not id_is_valid(str(id), pt2):
                invalid_ids.append(id)
    return invalid_ids


def id_is_valid(id: str, pt2: bool) -> bool:
    if pt2:
        # Get smallest repeating string
        # https://stackoverflow.com/questions/38607916/how-to-split-repeated-strings-into-list
        match = re.match(r"(.*?)(?:\1)*$", id)
        assert match is not None  # the pattern matches every string
        # If smallest repeated string is length of id, it's still valid
        return len(id) == len(match.group(1))
    # Invalid IDs all have an even amount of digits
    if not len(id) % 2 == 0:
        return True
    # Split ID in half and compare
    mid = len(id) // 2
    return id[:mid] != id[mid:]


def sum_invalid_ids(lines: list[str], pt2: bool = False) -> int:
    id_ranges = parse_data(lines)
    return sum(check_ids(id_ranges, pt2))
