"""Advent of Code 2025, day 1: https://adventofcode.com/2025/day/1"""

import re

from aoc.utils import lines

DIAL_SIZE = 100
START_POSITION = 50


def part1(data: str) -> int:
    return zero_counter(lines(data), START_POSITION, False)


def part2(data: str) -> int:
    return zero_counter(lines(data), START_POSITION, True)


def parse_move(instr: str) -> tuple[str, int]:
    match = re.match(r"(L|R)(\d+)", instr)
    if match is None:
        raise ValueError(f"Not a move: {instr!r}")
    direction, distance = match.groups()
    return direction, int(distance)


def move_and_count(
    position: int, direction: str, distance: int
) -> tuple[int, int, bool]:
    if distance == 0:
        new_position = position
        return new_position, 0, (new_position == 0)

    # distance to first time we hit 0 (in terms of clicks) for the given direction
    if direction == "R":
        first_t = (DIAL_SIZE - (position % DIAL_SIZE)) % DIAL_SIZE
    else:  # "L"
        first_t = position % DIAL_SIZE

    if first_t == 0:
        first_t = DIAL_SIZE

    if distance < first_t:
        crossings = 0
    else:
        crossings = 1 + (distance - first_t) // DIAL_SIZE

    step = distance if direction == "R" else -distance
    new_position = (position + step) % DIAL_SIZE
    landed = new_position == 0
    return new_position, crossings, landed


def zero_counter(lines: list[str], start: int, count_crossings: bool) -> int:
    position = start
    zero_count = 0

    for line in lines:
        direction, distance = parse_move(line)
        position, crossings, landed = move_and_count(position, direction, distance)

        if count_crossings:
            zero_count += crossings
        elif landed:
            zero_count += 1

    return zero_count
