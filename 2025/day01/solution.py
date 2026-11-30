"""
Advent of Code 2025 - Day 1
"""

import re

DIAL_SIZE = 100
START_POSITION = 50


def part1(data: str) -> int | str:
    """
    Solve part 1 of the puzzle.

    Args:
        data: The puzzle input as a string

    Returns:
        The solution to part 1
    """
    lines = data.strip().split('\n')
    return zero_counter(lines, 50, False)


def part2(data: str) -> int | str:
    """
    Solve part 2 of the puzzle.

    Args:
        data: The puzzle input as a string

    Returns:
        The solution to part 2
    """
    lines = data.strip().split('\n')
    return zero_counter(lines, 50, True)

def parse_move(instr: str) -> tuple[str, int]:
    direction, distance = re.match(r"(L|R)(\d+)", instr).groups()
    return direction, int(distance)

def move_and_count(position: int, direction: str, distance: int) -> tuple[int, int, bool]:
    distance = int(distance)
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
    landed = (new_position == 0)
    return new_position, crossings, landed

def zero_counter(lines: list[str], start: int, count_crossings: bool) -> int:
    position = start
    zero_count = 0

    for line in lines:
        direction, distance = parse_move(line)
        position, crossings, landed = move_and_count(position, direction, distance)

        if count_crossings:
            zero_count += crossings
        else:
            if landed:
                zero_count += 1

    return zero_count


if __name__ == "__main__":
    # Quick test when running the file directly
    with open("test_input.txt", "r") as f:
        test_data = f.read()

    print(f"Part 1 (test): {part1(test_data)}")
    print(f"Part 2 (test): {part2(test_data)}")
