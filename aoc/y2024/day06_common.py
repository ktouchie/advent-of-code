"""Advent of Code 2024, day 6: helpers shared by both parts."""

from aoc.utils import DOWN, LEFT, RIGHT, UP

Grid = list[list[str]]

guard_directions = {
    "^": UP,
    ">": RIGHT,
    "v": DOWN,
    "<": LEFT,
}

# Direction after the guard turns right
turn_right = {"^": ">", ">": "v", "v": "<", "<": "^"}


def find_guard(grid: Grid) -> tuple[int, int, str]:
    for row in range(len(grid)):
        guard_in_row = set(guard_directions.keys()).intersection(set(grid[row]))
        if guard_in_row:
            guard_direction = guard_in_row.pop()
            col = grid[row].index(guard_direction)
            return row, col, guard_direction
    raise ValueError("No guard in the grid")


def move_guard(row: int, col: int, direction: str) -> tuple[int, int]:
    row_delta, col_delta = guard_directions[direction]
    return row + row_delta, col + col_delta
