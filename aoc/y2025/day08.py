"""Advent of Code 2025, day 8: https://adventofcode.com/2025/day/8"""

from itertools import combinations
from math import sqrt

from aoc.utils import UnionFind, lines

# The example connects 10 pairs, the real input 1000.
EXAMPLE_PAIRS, REAL_PAIRS = 10, 1000


def part1(data: str) -> int:
    """distance between two 3D points is:
    sqrt(((p1-q1)**2) + ((p2-q2)**2) + ((p3-q3)**2))
    """
    boxes = lines(data)
    pairs = EXAMPLE_PAIRS if len(boxes) < 100 else REAL_PAIRS
    return get_circuits(boxes, pairs)


def part2(data: str) -> int:
    boxes = lines(data)
    raise NotImplementedError(f"({len(boxes)} lines read)")


Connection = tuple[str, str, float]


def get_circuits(lines: list[str], pairs: int) -> int:
    combo_distances = get_combo_distances(list(combinations(lines, 2)))
    # Shortest first. The sort is stable, so ties keep their original order.
    combo_distances.sort(key=lambda combo: combo[2])
    circuit_list: list[set[str]] = []
    for new_circuit in combo_distances[:pairs]:
        circuit_used = False
        for circuit in circuit_list:
            for junction_box in new_circuit[:2]:
                if junction_box in circuit:
                    if circuit_used:
                        break
                    circuit.update({new_circuit[0], new_circuit[1]})
                    circuit_used = True
        if not circuit_used:
            circuit_list.append({new_circuit[0], new_circuit[1]})
    merged_sets = merge_sets(circuit_list)
    three_longest = sorted(merged_sets, key=len, reverse=True)[:3]
    return len(three_longest[0]) * len(three_longest[1]) * len(three_longest[2])


def get_combo_distances(combolist: list[tuple[str, str]]) -> list[Connection]:
    combo_distances = []
    for combo in combolist:
        p1, p2, p3 = (int(i) for i in combo[0].split(","))
        q1, q2, q3 = (int(i) for i in combo[1].split(","))
        distance = sqrt(((p1 - q1) ** 2) + ((p2 - q2) ** 2) + ((p3 - q3) ** 2))
        combo_distances.append((f"{p1},{p2},{p3}", f"{q1},{q2},{q3}", distance))
    return combo_distances


def merge_sets(sets: list[set[str]]) -> list[set[str]]:
    """Merge every set that shares an item into one."""
    uf: UnionFind[str] = UnionFind()

    for s in sets:
        items = list(s)
        uf.find(items[0])  # register single-item sets too
        for i in range(1, len(items)):
            uf.union(items[0], items[i])

    return uf.groups()
