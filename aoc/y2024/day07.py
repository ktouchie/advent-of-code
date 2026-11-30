"""Advent of Code 2024, day 7: https://adventofcode.com/2024/day/7"""

import itertools
from collections.abc import Callable

from aoc.utils import ints, lines

Operator = Callable[[int, int], int]


def part1(data: str) -> int:
    return try_all_operators(parse_equations(data), [add, multiply])


def part2(data: str) -> int:
    return try_all_operators(parse_equations(data), [add, multiply, concat])


def parse_equations(data: str) -> list[tuple[int, list[int]]]:
    # One (test value, numbers) pair per line. A list rather than a dict,
    # because two equations can have the same test value.
    equations = []
    for line in lines(data):
        test_value, *numbers = ints(line)
        equations.append((test_value, numbers))
    return equations


def try_all_operators(
    equations: list[tuple[int, list[int]]], operators: list[Operator]
) -> int:
    # Sum of the test values that some combination of operators can produce
    total = 0
    for test_value, equation in equations:
        operator_combinations = itertools.product(operators, repeat=len(equation) - 1)
        for operator_combination in operator_combinations:
            result = equation[0]
            for i in range(1, len(equation)):
                result = operator_combination[i - 1](result, equation[i])
            if result == test_value:
                total += test_value
                break
    return total


def add(a: int, b: int) -> int:
    return a + b


def multiply(a: int, b: int) -> int:
    return a * b


def concat(a: int, b: int) -> int:
    return int(str(a) + str(b))
