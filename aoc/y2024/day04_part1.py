"""Advent of Code 2024, day 4: https://adventofcode.com/2024/day/4"""

from aoc.utils import DIRS8, in_bounds, lines


def part1(data: str) -> int:
    return find_words_in_grid(lines(data), "XMAS")


def check_word_in_direction(
    row: int, col: int, row_delta: int, col_delta: int, word: str, grid: list[str]
) -> bool:
    # Check for each letter in the word
    for i, letter in enumerate(word):
        new_row = row + i * row_delta
        new_col = col + i * col_delta
        # Check that next direction is in the grid
        if not in_bounds(grid, new_row, new_col):
            return False
        # Check that the next letter is the same as the next letter in the word
        if grid[new_row][new_col] != letter:
            return False
    return True


def find_words_in_grid(grid: list[str], word: str) -> int:
    found_words = 0
    # Iterate over every letter in the grid
    for row in range(len(grid)):
        for col in range(len(grid[0])):
            for row_delta, col_delta in DIRS8:
                if check_word_in_direction(row, col, row_delta, col_delta, word, grid):
                    found_words += 1

    return found_words
