"""
Advent of Code 2025 - Day 2
"""

import re


def part1(data: str) -> int | str:
    """
    Solve part 1 of the puzzle.

    Args:
        data: The puzzle input as a string

    Returns:
        The solution to part 1
    """
    lines = data.strip().split('\n')

    return sum_invalid_ids(lines)


def part2(data: str) -> int | str:
    """
    Solve part 2 of the puzzle.

    Args:
        data: The puzzle input as a string

    Returns:
        The solution to part 2
    """
    lines = data.strip().split('\n')

    return sum_invalid_ids(lines, True)

def parse_data(lines: str) -> tuple[int, int]:
    id_ranges = []
    line = lines[0]
    for id_range in line.split(','):
        id_ranges.append(id_range.split('-'))
    return id_ranges

def check_ids(id_ranges: list[tuple[int, int]], pt2: bool=False) -> list[int]:
    invalid_ids = []
    for start, limit in id_ranges:
        for id in range(int(start), int(limit)+1):
            if not id_is_valid(str(id), pt2):
                invalid_ids.append(id)
    return invalid_ids

def id_is_valid(id: str, pt2: bool) -> bool:
    if pt2:
        # Get smallest repeating string
        # https://stackoverflow.com/questions/38607916/how-to-split-repeated-strings-into-list
        match = re.match(r'(.*?)(?:\1)*$', id)
        # If smallest repeated string is length of id, it's still valid
        return len(id) == len(match.group(1))
    else:
        # Invalid IDs all have an even amount of digits
        if not len(id) % 2 == 0:
            return True
        # Split ID in half and compare
        mid = len(id) // 2
        return id[:mid] != id[mid:]

def sum_invalid_ids(lines: str, pt2: bool=False) -> int:
    id_ranges = parse_data(lines)
    return sum(check_ids(id_ranges, pt2))


if __name__ == "__main__":
    # Quick test when running the file directly
    with open("test_input.txt", "r") as f:
        test_data = f.read()

    print(f"Part 1 (test): {part1(test_data)}")
    print(f"Part 2 (test): {part2(test_data)}")
