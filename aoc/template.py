"""The file `aoc new` creates for each day. Edit it to change future days."""

SOLUTION_TEMPLATE = '''\
"""Advent of Code {year}, day {day}: https://adventofcode.com/{year}/day/{day}"""

from aoc.utils import lines


def part1(data: str) -> int:
    rows = lines(data)
    raise NotImplementedError(f"({{len(rows)}} lines read)")


def part2(data: str) -> int:
    rows = lines(data)
    raise NotImplementedError(f"({{len(rows)}} lines read)")
'''
