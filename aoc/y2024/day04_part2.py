"""Advent of Code 2024, day 4: https://adventofcode.com/2024/day/4"""

from aoc.utils import DIAGONALS, in_bounds, lines


def part2(data: str) -> int:
    return find_x_mas_in_grid(lines(data))


def check_for_x_mas(row: int, col: int, grid: list[str]) -> bool:
    # Check all directions from 'A' are valid in grid
    for row_delta, col_delta in DIAGONALS:
        if not in_bounds(grid, row + row_delta, col + col_delta):
            return False
    # Start with upper left direction
    row_delta, col_delta = -1, -1
    # Check for 'MAS' on both diagonals
    diagonal1 = {
        grid[row + row_delta][col + col_delta],
        grid[row - row_delta][col - col_delta],
    }
    diagonal2 = {
        grid[row - row_delta][col + col_delta],
        grid[row + row_delta][col - col_delta],
    }
    return diagonal1 == diagonal2 == {"M", "S"}


def find_x_mas_in_grid(grid: list[str]) -> int:
    found_words = 0
    # Iterate over every letter in the grid
    for row in range(len(grid)):
        for col in range(len(grid[0])):
            if grid[row][col] == "A":
                if check_for_x_mas(row, col, grid):
                    found_words += 1

    return found_words
