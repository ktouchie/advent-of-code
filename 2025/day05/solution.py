"""
Advent of Code 2025 - Day 5
"""


def part1(data: str) -> int | str:
    """
    Solve part 1 of the puzzle.

    Args:
        data: The puzzle input as a string

    Returns:
        The solution to part 1
    """
    lines = data.strip().split('\n')

    return count_fresh_ingredients(lines)


def part2(data: str) -> int | str:
    """
    Solve part 2 of the puzzle.

    Args:
        data: The puzzle input as a string

    Returns:
        The solution to part 2
    """
    lines = data.strip().split('\n')

    return get_all_ingredients(lines)

def parse_data(lines: list[str]) -> tuple[set[int], set[int]]:
    fresh_ingredient_ranges = []
    ingredients = []
    for item in lines:
        if item.find("-") >= 0:
            fresh_ingredient_ranges.append([int(x) for x in item.split("-")])
        elif len(item) > 0:
            ingredients.append(int(item))
    return fresh_ingredient_ranges, ingredients

def count_fresh_ingredients(lines: list[str]) -> int:
    fresh_ingredient_ranges, ingredients = parse_data(lines)
    fresh_ingredients = set()
    for ing in ingredients:
        for fir in fresh_ingredient_ranges:
            if int(fir[0]) <= int(ing) <= int(fir[1]):
                fresh_ingredients.add(int(ing))
    return len(fresh_ingredients)

def fix_overlapping_ranges(fresh_ingredient_ranges: tuple[set[int], set[int]]):
    ranges = [sorted(list(r)) for r in fresh_ingredient_ranges]

    # Sort by starting point
    ranges.sort(key=lambda r: r[0])

    merged_ranges = []
    current_start, current_end = ranges[0]
    for start, end in ranges[1:]:
        # Overlap if the next range begins before the current one ends
        if start <= current_end and end >= current_start:
            # Extend the current range if needed
            current_end = max(current_end, end)
        else:
            # No overlap → save the current merged range and start a new one
            merged_ranges.append([current_start, current_end])
            current_start, current_end = start, end

    # Add the final range
    merged_ranges.append([current_start, current_end])
    return merged_ranges

def get_all_fresh_ingredients(merged_ranges: list[list[str]]) -> set[int]:
    nb_fresh_ingredients = 0
    for mr in merged_ranges:
        nb_fresh_ingredients += int(mr[1]) - int(mr[0]) + 1
    return nb_fresh_ingredients

def get_all_ingredients(lines: list[str]) -> int:
    fresh_ingredient_ranges, _ = parse_data(lines)
    merged_ranges = fix_overlapping_ranges(fresh_ingredient_ranges)
    return get_all_fresh_ingredients(merged_ranges)

if __name__ == "__main__":
    # Quick test when running the file directly
    with open("test_input.txt", "r") as f:
        test_data = f.read()

    print(f"Part 1 (test): {part1(test_data)}")
    print(f"Part 2 (test): {part2(test_data)}")
