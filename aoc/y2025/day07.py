"""Advent of Code 2025, day 7: https://adventofcode.com/2025/day/7"""

from aoc.utils import grid


def part1(data: str) -> int:
    return count_splits(grid(data))


def part2(data: str) -> int:
    return count_timelines(grid(data))


def count_splits(cells: list[list[str]]) -> int:
    """Draws the beams (`|`) down the grid and counts the splitters hit."""
    nb_splits = 0
    last = len(cells) - 1
    for y, line in enumerate(cells):
        for x in range(len(line)):
            if cells[y][x] == "S":
                cells[y + 1][x] = "|"
            if cells[y][x] == "." and y > 0 and cells[y - 1][x] == "|":
                cells[y][x] = "|"
            if cells[y][x] == "^" and cells[y - 1][x] == "|" and y < last:
                if cells[y + 1][x - 1] == ".":
                    cells[y + 1][x - 1] = "|"
                if cells[y + 1][x + 1] == ".":
                    cells[y + 1][x + 1] = "|"
                nb_splits += 1
            if cells[y][x] == "|" and y < last and cells[y + 1][x] == ".":
                cells[y + 1][x] = "|"
    return nb_splits


def count_timelines(cells: list[list[str]]) -> int:
    """Replaces cells with how many timelines reach them, row by row."""
    counts: list[list[str | int]] = [list(row) for row in cells]
    last = len(counts) - 1
    for y, line in enumerate(counts):
        for x in range(len(line)):
            here = counts[y][x]
            if here == "S":
                counts[y + 1][x] = 1
            above = counts[y - 1][x]
            if here == "^" and isinstance(above, int):
                for side in (x - 1, x + 1):
                    below = counts[y + 1][side]
                    counts[y + 1][side] = above + (
                        below if isinstance(below, int) else 0
                    )
            if isinstance(here, int) and y < last:
                below = counts[y + 1][x]
                if isinstance(below, int):
                    counts[y + 1][x] = below + here
                elif below == ".":
                    counts[y + 1][x] = here
    return sum(i for i in counts[-1] if isinstance(i, int))
