"""Advent of Code 2025, day 3: https://adventofcode.com/2025/day/3"""

from aoc.utils import lines


def part1(data: str) -> int:
    return get_total_joltage(lines(data))


def part2(data: str) -> int:
    return get_total_joltage(lines(data), 12)


def get_joltage(line: str, nb_batteries: int = 2) -> int:
    batteries = list(line)
    total_nb_batteries = len(batteries)
    turned_on_batteries = []
    start = 0

    for remaining_batteries in range(nb_batteries, 0, -1):
        end = total_nb_batteries - remaining_batteries
        best_index = start
        best_battery = batteries[start]
        for i in range(start, end + 1):
            if batteries[i] > best_battery:
                best_index = i
                best_battery = batteries[i]

        turned_on_batteries.append(best_battery)
        start = best_index + 1

    return int("".join(turned_on_batteries))


def get_total_joltage(lines: list[str], nb_batteries: int = 2) -> int:
    return sum(get_joltage(line, nb_batteries) for line in lines)
