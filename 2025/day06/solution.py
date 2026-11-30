"""
Advent of Code 2025 - Day 6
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

    int_list, operators = parse_data(lines)
    return operate(int_list, operators)


def part2(data: str) -> int | str:
    """
    Solve part 2 of the puzzle.

    Args:
        data: The puzzle input as a string

    Returns:
        The solution to part 2
    """
    # Remove strip for part two -- we need trailing whitespaces to keep columns in check
    lines = data.split('\n')
    to_operate, operators = parse_data_pt2(lines)
    return operate_pt2(to_operate, operators)

def parse_data(lines: list[str]) -> tuple[int, str]:
    int_list = []
    for i in range(len(lines)-1):
        int_line = [int(i) for i in lines[i].split()]
        int_list.append(int_line)
    return int_list, lines[-1].split()

def parse_data_pt2(lines: list[str]) -> tuple[int, list[str]]:
    max_len = max(len(line) for line in lines)
    padded = [s + " " * (max_len - len(s)) for s in lines]
    operators = padded.pop(-1).split()[::-1]
    to_operate = [[] for x in range(len(operators))]
    j = 0
    # Horizontally
    for i in range(len(padded[0])):
        chars = None
        # Vertically
        for line in padded:
            reversed_line = line[::-1]
            if reversed_line[i] != ' ':
                if chars is None:
                    chars = reversed_line[i]
                else:
                    chars += reversed_line[i]
        if chars is not None:
            to_operate[j].append(chars)
        else:
            j += 1
    return to_operate, operators

def operate_pt2(to_operate: list[str], operators: list[str]) -> int:
    total_to_sum = 0
    for i in range(len(operators)):
        total = None
        for j in range(len(to_operate[i])):

            if total is None:
                total = int(to_operate[i][j])
            elif operators[i] == '*':
                total *= int(to_operate[i][j])
            elif operators[i] == '+':
                total += int(to_operate[i][j])
        total_to_sum += total
    return total_to_sum




def operate(int_list: list[list[int]], operators: list[str]) -> list[list[int]]:
    total_to_sum = []
    # Horizontal
    for i in range(len(operators)):
        total = None
        # Vertical
        for j in range(len(int_list)):
            print(total)
            if total is None:
                total = int_list[j][i]
            elif operators[i] == '*':
                total *= int_list[j][i]
            elif operators[i] == '+':
                total += int_list[j][i]
            print(f"j={j}, i={i}")
            print(int_list[j][i])
            print("")
        total_to_sum.append(total)
    print(total_to_sum)
    return sum(total_to_sum)

if __name__ == "__main__":
    # Quick test when running the file directly
    with open("test_input.txt", "r") as f:
        test_data = f.read()

    print(f"Part 1 (test): {part1(test_data)}")
    print(f"Part 2 (test): {part2(test_data)}")
