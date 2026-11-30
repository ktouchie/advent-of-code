"""Advent of Code 2024, day 6: https://adventofcode.com/2024/day/6"""

from aoc.utils import grid as parse_grid
from aoc.utils import in_bounds
from aoc.y2024.day06_common import Grid, find_guard, move_guard, turn_right

Path = set[tuple[int, int, str]]


class InfiniteLoop(Exception):
    """The guard is back at a position, facing the same way."""


def part2(data: str) -> int:
    grid = parse_grid(data)
    # Starting position and direction
    row, col, direction = find_guard(grid)
    path = mark_path(row, col, direction, grid)
    return len(simulate_obstacle_placement(grid, path, row, col, direction))


def mark_path(
    row: int, col: int, direction: str, grid: Grid, path: Path | None = None
) -> Path:
    # Initialize path if it's the first time
    if path is None:
        path = {(row, col, direction)}
    else:
        if (row, col, direction) in path:
            raise InfiniteLoop
        path.add((row, col, direction))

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

        if (next_row, next_col, direction) in path:
            raise InfiniteLoop
        path.add((next_row, next_col, direction))
        row, col = next_row, next_col


def simulate_obstacle_placement(
    grid: Grid,
    path: Path,
    starting_row: int,
    starting_col: int,
    starting_direction: str,
) -> set[tuple[int, int]]:
    obstacles_causing_infinite_loop = set()
    for row, col, _direction in path:
        grid[row][col] = "#"
        try:
            mark_path(starting_row, starting_col, starting_direction, grid)
        except InfiniteLoop:
            if not row == starting_row or not col == starting_col:
                obstacles_causing_infinite_loop.add((row, col))
        finally:
            grid[row][col] = "."
    return obstacles_causing_infinite_loop
