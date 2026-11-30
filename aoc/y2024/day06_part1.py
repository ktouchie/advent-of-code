"""Advent of Code 2024, day 6: https://adventofcode.com/2024/day/6"""

from aoc.utils import grid as parse_grid
from aoc.utils import in_bounds
from aoc.y2024.day06_common import Grid, find_guard, move_guard, turn_right


def part1(data: str) -> int:
    grid = parse_grid(data)
    row, col, direction = find_guard(grid)
    # To see the path: aoc.utils.print_grid(grid, path)
    return len(mark_path(row, col, direction, grid))


def mark_path(
    row: int,
    col: int,
    direction: str,
    grid: Grid,
    path: set[tuple[int, int]] | None = None,
) -> set[tuple[int, int]]:
    # Initialize path if it's the first time
    if path is None:
        path = {(row, col)}
    else:
        path.add((row, col))

    while True:
        # Move the guard in the current direction
        next_row, next_col = move_guard(row, col, direction)

        # Check if the next position is out of the grid
        if not in_bounds(grid, next_row, next_col):
            return path

        # Check if the next position is an obstacle
        if grid[next_row][next_col] == "#":
            # Turn right and continue
            direction = turn_right[direction]
            return mark_path(row, col, direction, grid, path)

        path.add((next_row, next_col))
        row, col = next_row, next_col
