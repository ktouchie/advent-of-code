"""Advent of Code 2024, day 2: https://adventofcode.com/2024/day/2"""

from aoc.utils import ints, lines


def part1(data: str) -> int:
    return sum(is_safe(report_list) for report_list in parse_lists(data))


def part2(data: str) -> int:
    return check_list_safety(parse_lists(data))


def parse_lists(data: str) -> list[list[int]]:
    # One list of numbers per line
    return [ints(line) for line in lines(data)]


def check_list_safety(report_lists: list[list[int]]) -> int:
    # Initialize safe lists counter
    safe_lists = 0
    # Check each list for safety
    for report_list in report_lists:
        if is_safe(report_list):
            safe_lists += 1
        else:
            # Check if removing one element makes the list safe
            for i in range(len(report_list)):
                # All elements except the one at index i
                modified_list = report_list[:i] + report_list[i + 1 :]
                if is_safe(modified_list):
                    safe_lists += 1
                    break

    return safe_lists


def is_safe(report_list: list[int]) -> bool:
    if len(report_list) < 2:
        return False

    ascending = report_list[0] < report_list[1]
    return check_list_progression(report_list, ascending)


def check_list_progression(report_list: list[int], ascending: bool) -> bool:
    # Check if the list is safe
    current_num = report_list[0]
    for i in report_list[1:]:
        if not check_difference(current_num, i, ascending):
            return False
        current_num = i
    return True


def check_difference(first: int, second: int, ascending: bool = True) -> bool:
    # Check if the difference between two numbers is safe
    if abs(first - second) < 4:
        # Check if the numbers continue ascending or descending order
        if (ascending and first < second) or (not ascending and first > second):
            return True
    return False
