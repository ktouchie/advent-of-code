"""The files `aoc new` creates for each day. Edit them to change future days."""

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

TEST_TEMPLATE = '''\
"""Tests for Advent of Code {year}, day {day}."""

import pytest

from aoc.cli import load_solver
from aoc.paths import read_example

# The answers the puzzle text gives for the example. Fill each one in when you
# know it; until then that part's test is skipped.
EXAMPLE_ANSWERS: dict[int, int | str | None] = {{1: None, 2: None}}


@pytest.mark.parametrize("part", [1, 2])
def test_example(part: int) -> None:
    expected = EXAMPLE_ANSWERS[part]
    if expected is None:
        pytest.skip("example answer not filled in yet")
    solve = load_solver({year}, {day}, part)
    try:
        answer = solve(read_example({year}, {day}, part))
    except NotImplementedError:
        pytest.skip("not solved yet")
    assert answer == expected
'''
