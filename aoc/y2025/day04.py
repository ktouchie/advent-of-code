"""Advent of Code 2025, day 4: https://adventofcode.com/2025/day/4"""

from aoc.utils import DIRS8, grid, neighbours

Grid = list[list[str]]


def part1(data: str) -> int:
    return len(collect_paper_rolls(grid(data)))


def part2(data: str) -> int:
    return collect_paper_rolls_rec(grid(data))


def collect_paper_rolls(paper_grid: Grid) -> list[tuple[int, int]]:
    collected_paper_rolls = []

    for row, cells in enumerate(paper_grid):
        for col, cell in enumerate(cells):
            if cell != "@":
                continue

            neighbour_count = sum(
                paper_grid[n_row][n_col] == "@"
                for n_row, n_col in neighbours(paper_grid, row, col, DIRS8)
            )
            if neighbour_count < 4:
                collected_paper_rolls.append((row, col))

    return collected_paper_rolls


def update_grid(paper_grid: Grid, removed_paper_rolls: list[tuple[int, int]]) -> Grid:
    removed = set(removed_paper_rolls)
    return [
        ["." if (row, col) in removed else cell for col, cell in enumerate(cells)]
        for row, cells in enumerate(paper_grid)
    ]


def collect_paper_rolls_rec(paper_grid: Grid) -> int:
    """Total rolls removed, repeating until no more can be removed."""
    removed_rolls = collect_paper_rolls(paper_grid)
    if not removed_rolls:
        return 0
    new_grid = update_grid(paper_grid, removed_rolls)
    return len(removed_rolls) + collect_paper_rolls_rec(new_grid)
