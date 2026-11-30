"""
Advent of Code 2025 - Day 3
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

    return get_total_joltage(lines)


def part2(data: str) -> int | str:
    """
    Solve part 2 of the puzzle.

    Args:
        data: The puzzle input as a string

    Returns:
        The solution to part 2
    """
    lines = data.strip().split('\n')

    return get_total_joltage(lines, 12)

def get_joltage(line: str, nb_batteries: int=2) -> int:
    batteries = list(line)
    total_nb_batteries = len(batteries)
    turned_on_batteries = []
    start = 0

    for remaining_batteries in range(nb_batteries, 0, -1):
        end = total_nb_batteries - remaining_batteries
        best_index = start
        best_battery = batteries[start]
        for i in range (start, end + 1):
            if batteries[i] > best_battery:
                best_index = i
                best_battery = batteries[i]

        turned_on_batteries.append(best_battery)
        start = best_index + 1

    return int("".join(turned_on_batteries))


def get_total_joltage(lines: list[str], nb_batteries: int=2) -> int:
    total_joltage = 0
    for line in lines:
        print(get_joltage(line, nb_batteries))
        total_joltage += get_joltage(line, nb_batteries)
    return total_joltage


if __name__ == "__main__":
    # Quick test when running the file directly
    with open("test_input.txt", "r") as f:
        test_data = f.read()

    print(f"Part 1 (test): {part1(test_data)}")
    print(f"Part 2 (test): {part2(test_data)}")
