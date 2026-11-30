"""Advent of Code 2024, day 8: https://adventofcode.com/2024/day/8"""

from collections import defaultdict
from collections.abc import Callable

from aoc.utils import grid as parse_grid
from aoc.utils import in_bounds

Grid = list[list[str]]
Point = tuple[int, int]  # (row, col)


def part1(data: str) -> int:
    return count_antinodes(data, antinodes_part1)


def part2(data: str) -> int:
    return count_antinodes(data, antinodes_part2)


def find_antennas(grid: Grid) -> dict[str, list[Point]]:
    # Positions of each antenna frequency, as (row, col)
    coordinates = defaultdict(list)
    for row_index, row in enumerate(grid):
        for col_index, item in enumerate(row):
            if not item == ".":
                coordinates[item].append((row_index, col_index))
    return coordinates


def antinodes_part1(antenna1: Point, antenna2: Point, grid: Grid) -> set[Point]:
    # One antinode on each side, as far from its antenna as the antennas are
    # from each other
    row1, col1 = antenna1
    row2, col2 = antenna2
    candidates = {
        (2 * row1 - row2, 2 * col1 - col2),
        (2 * row2 - row1, 2 * col2 - col1),
    }
    return {point for point in candidates if in_bounds(grid, *point)}


def antinodes_part2(antenna1: Point, antenna2: Point, grid: Grid) -> set[Point]:
    # Every grid point in line with both antennas, from antenna2 away from
    # antenna1. Called both ways round to cover the whole line.
    row1, col1 = antenna1
    row2, col2 = antenna2

    # Add the second antenna as an antinode
    antinodes = {antenna2}

    # Calculate the direction of antennas
    d_row, d_col = row2 - row1, col2 - col1

    # Add the antinodes
    new_row, new_col = row2 + d_row, col2 + d_col
    while in_bounds(grid, new_row, new_col):
        antinodes.add((new_row, new_col))
        new_row += d_row
        new_col += d_col

    return antinodes


def count_antinodes(
    data: str, find_antinodes: Callable[[Point, Point, Grid], set[Point]]
) -> int:
    grid = parse_grid(data)
    antinodes = set()
    for values in find_antennas(grid).values():
        for i in range(len(values)):
            for j in range(i + 1, len(values)):
                antinodes.update(find_antinodes(values[i], values[j], grid))
                antinodes.update(find_antinodes(values[j], values[i], grid))
    return len(antinodes)
