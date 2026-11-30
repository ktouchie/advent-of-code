"""Advent of Code 2025, day 5: https://adventofcode.com/2025/day/5"""

from aoc.utils import lines

Range = tuple[int, int]


def part1(data: str) -> int:
    return count_fresh_ingredients(lines(data))


def part2(data: str) -> int:
    return get_all_ingredients(lines(data))


def parse_data(lines: list[str]) -> tuple[list[Range], list[int]]:
    fresh_ingredient_ranges = []
    ingredients = []
    for item in lines:
        if "-" in item:
            start, end = item.split("-")
            fresh_ingredient_ranges.append((int(start), int(end)))
        elif item:
            ingredients.append(int(item))
    return fresh_ingredient_ranges, ingredients


def count_fresh_ingredients(lines: list[str]) -> int:
    fresh_ingredient_ranges, ingredients = parse_data(lines)
    fresh_ingredients = set()
    for ing in ingredients:
        for start, end in fresh_ingredient_ranges:
            if start <= ing <= end:
                fresh_ingredients.add(ing)
    return len(fresh_ingredients)


def fix_overlapping_ranges(fresh_ingredient_ranges: list[Range]) -> list[Range]:
    # Sort by starting point
    ranges = sorted(fresh_ingredient_ranges)

    merged_ranges = []
    current_start, current_end = ranges[0]
    for start, end in ranges[1:]:
        # Overlap if the next range begins before the current one ends
        if start <= current_end and end >= current_start:
            # Extend the current range if needed
            current_end = max(current_end, end)
        else:
            # No overlap → save the current merged range and start a new one
            merged_ranges.append((current_start, current_end))
            current_start, current_end = start, end

    # Add the final range
    merged_ranges.append((current_start, current_end))
    return merged_ranges


def get_all_fresh_ingredients(merged_ranges: list[Range]) -> int:
    return sum(end - start + 1 for start, end in merged_ranges)


def get_all_ingredients(lines: list[str]) -> int:
    fresh_ingredient_ranges, _ = parse_data(lines)
    merged_ranges = fix_overlapping_ranges(fresh_ingredient_ranges)
    return get_all_fresh_ingredients(merged_ranges)
