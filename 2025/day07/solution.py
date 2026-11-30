"""
Advent of Code 2025 - Day 7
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

    # Your solution here
    return count_splits(lines)


def part2(data: str) -> int | str:
    """
    Solve part 2 of the puzzle.

    Args:
        data: The puzzle input as a string

    Returns:
        The solution to part 2
    """
    lines = data.strip().split('\n')

    return count_timelines(lines)

def parse_lines(lines: list[str]) -> list[list[str]]:
    new_list = []
    for line in lines:
        new_list.append(list(line))
    return new_list

def count_splits(lines: list[str]) -> int:
    parsed_lines = parse_lines(lines)
    nb_splits = 0
    for y in range(len(parsed_lines)):
        line = list(parsed_lines[y])
        for x in range(len(line)):
            if parsed_lines[y][x] == 'S':
                parsed_lines[y + 1][x] = '|'
            if parsed_lines[y][x] == '.' and y > 0 and parsed_lines[y - 1][x] == '|':
                parsed_lines[y][x] = '|'
            if parsed_lines[y][x] == '^' and parsed_lines[y - 1][x] == '|' and y < len(parsed_lines) - 1:
                if parsed_lines[y + 1][x - 1] == '.':
                    parsed_lines[y + 1][x - 1] = '|'
                if parsed_lines[y + 1][x + 1] == '.':
                    parsed_lines[y + 1][x + 1] = '|'
                nb_splits += 1
            if parsed_lines[y][x] == '|' and y < len(parsed_lines) -1 and parsed_lines[y + 1][x] == '.':
                parsed_lines[y + 1][x] = '|'
    return nb_splits

def count_timelines(lines: list[str]) -> int:
    parsed_lines = parse_lines(lines)
    for y in range(len(parsed_lines)):
        line = list(parsed_lines[y])
        for x in range(len(line)):
            if parsed_lines[y][x] == 'S':
                parsed_lines[y + 1][x] = 1
            if parsed_lines[y][x] == '^' and isinstance(parsed_lines[y - 1][x], int):
                if isinstance(parsed_lines[y + 1][x - 1], int):
                    parsed_lines[y + 1][x - 1] += parsed_lines[y - 1][x]
                else:
                    parsed_lines[y + 1][x - 1] = parsed_lines[y - 1][x]
                if isinstance(parsed_lines[y + 1][x + 1], int):
                    parsed_lines[y + 1][x + 1] += parsed_lines[y - 1][x]
                else:
                    parsed_lines[y + 1][x + 1] = parsed_lines[y - 1][x]
            if isinstance(parsed_lines[y][x], int) and y < len(parsed_lines) - 1:
                if isinstance(parsed_lines[y + 1][x], int):
                    parsed_lines[y + 1][x] += parsed_lines[y][x]
                elif parsed_lines[y + 1][x] == '.':
                    parsed_lines[y + 1][x] = parsed_lines[y][x]
    return sum(i for i in parsed_lines[-1] if isinstance(i, int))


if __name__ == "__main__":
    # Quick test when running the file directly
    with open("test_input.txt", "r") as f:
        test_data = f.read()

    print(f"Part 1 (test): {part1(test_data)}")
    print(f"Part 2 (test): {part2(test_data)}")
