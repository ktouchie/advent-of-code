"""Advent of Code 2025, day 6: https://adventofcode.com/2025/day/6"""

from aoc.utils import lines


def part1(data: str) -> int:
    int_list, operators = parse_data(lines(data))
    return operate(int_list, operators)


def part2(data: str) -> int:
    # Don't use lines() here: it strips the trailing spaces that keep the
    # columns aligned. Only drop the final newline.
    to_operate, operators = parse_data_pt2(data.rstrip("\n").split("\n"))
    return operate_pt2(to_operate, operators)


def parse_data(lines: list[str]) -> tuple[list[list[int]], list[str]]:
    int_list = [[int(n) for n in line.split()] for line in lines[:-1]]
    return int_list, lines[-1].split()


def parse_data_pt2(lines: list[str]) -> tuple[list[list[str]], list[str]]:
    max_len = max(len(line) for line in lines)
    padded = [s + " " * (max_len - len(s)) for s in lines]
    operators = padded.pop(-1).split()[::-1]
    to_operate: list[list[str]] = [[] for _ in range(len(operators))]
    j = 0
    # Horizontally
    for i in range(len(padded[0])):
        chars = None
        # Vertically
        for line in padded:
            reversed_line = line[::-1]
            if reversed_line[i] != " ":
                if chars is None:
                    chars = reversed_line[i]
                else:
                    chars += reversed_line[i]
        if chars is not None:
            to_operate[j].append(chars)
        else:
            j += 1
    return to_operate, operators


def apply(numbers: list[int], operator: str) -> int:
    """Combine numbers with `+` or `*`."""
    total = numbers[0]
    for number in numbers[1:]:
        if operator == "*":
            total *= number
        elif operator == "+":
            total += number
    return total


def operate_pt2(to_operate: list[list[str]], operators: list[str]) -> int:
    return sum(
        apply([int(n) for n in numbers], operator)
        for numbers, operator in zip(to_operate, operators, strict=True)
    )


def operate(int_list: list[list[int]], operators: list[str]) -> int:
    # Each column is one problem: its numbers top to bottom, and an operator
    return sum(
        apply([row[i] for row in int_list], operator)
        for i, operator in enumerate(operators)
    )
