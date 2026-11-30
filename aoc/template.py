"""The file `aoc new` creates for each day. Edit it to change future days."""

SOLUTION_TEMPLATE = '''\
"""Advent of Code {year}, day {day}: https://adventofcode.com/{year}/day/{day}"""

from aoc.utils import lines

# More helpers in aoc/utils.py: grid, ints, blocks, DIRS4, DIRS8, in_bounds,
# neighbours, UnionFind


def parse(data: str) -> list[str]:
    """Turn the raw input into what both parts need. Change the return type
    to match, e.g. `grid(data)` returns list[list[str]]."""
    return lines(data)


def part1(data: str) -> int | str:
    rows = parse(data)
    # Replace the line below with your solution and return the answer.
    raise NotImplementedError(f"({{len(rows)}} lines read)")


def part2(data: str) -> int | str:
    rows = parse(data)
    # Replace the line below with your solution and return the answer.
    raise NotImplementedError(f"({{len(rows)}} lines read)")
'''
