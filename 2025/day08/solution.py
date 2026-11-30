"""
Advent of Code 2025 - Day 8
"""
from itertools import combinations
from math import sqrt


def part1(data: str) -> int | str:
    """
    Solve part 1 of the puzzle.

    distance between two 3D points is:
    sqrt(((p1-q1)**2) + ((p2-q2)**2) + ((p3-q3)**2))

    Args:
        data: The puzzle input as a string

    Returns:
        The solution to part 1
    """
    lines = data.strip().split('\n')

    # Your solution here
    return get_circuits(lines, 10)


def part2(data: str) -> int | str:
    """
    Solve part 2 of the puzzle.

    Args:
        data: The puzzle input as a string

    Returns:
        The solution to part 2
    """
    lines = data.strip().split('\n')

    # Your solution here
    return 0

def get_circuits(lines: list[str], pairs: int) -> list[str]:
    combos = combinations(lines, 2)
    combolist = []
    circuit_list = []
    for combo in combos:
        combolist.append(combo)
    combo_distances = get_combo_distances(combolist)
    i = 0
    while i < pairs:
        circuit_used = False
        new_circuit = combo_distances.pop(get_shortest_distance_combo_idx(combo_distances))
        for j, circuit in enumerate(circuit_list):
            for junction_box in new_circuit:
                # print(f"junction box: {junction_box}")
                # print(f"new circuit: {new_circuit}")
                if junction_box in circuit:
                    if circuit_used:
                        break
                    else:
                        circuit_list[j].update(set([new_circuit[0], new_circuit[1]]))
                        # print(f"merged circuit: {circuit_list[j]}")
                        circuit_used = True
        if not circuit_used:
            circuit_list.append(set([new_circuit[0], new_circuit[1]]))
        i += 1
    merged_sets = merge_sets(circuit_list)
    three_longest = sorted(merged_sets, key=len, reverse=True)[:3]
    print(three_longest)
    return len(three_longest[0]) * len(three_longest[1]) * len(three_longest[2])


def get_combo_distances(combolist: list[tuple[str]]) -> list[list[list[int, float]]]:
    combo_distances: list[int] = []
    for combo in combolist:
        p1, p2, p3 = tuple(int(i) for i in combo[0].split(','))
        q1, q2, q3 = tuple(int(i) for i in combo[1].split(','))
        combo_distances.append([f"{p1},{p2},{p3}", f"{q1},{q2},{q3}", sqrt(((p1-q1)**2) + ((p2-q2)**2) + ((p3-q3)**2))])
    return combo_distances

def get_shortest_distance_combo_idx(combo_distances: list[list[list[int, float]]]) -> int:
    return min(range(len(combo_distances)), key=lambda i: combo_distances[i][2])

def merge_sets(sets):
    uf = UnionFind()

    for s in sets:
        items = list(s)
        for i in range(1, len(items)):
            uf.union(items[0], items[i])

    groups = {}
    for s in sets:
        for item in s:
            root = uf.find(item)
            groups.setdefault(root, set()).add(item)

    return list(groups.values())



if __name__ == "__main__":
    # Quick test when running the file directly
    with open("test_input.txt", "r") as f:
        test_data = f.read()

    print(f"Part 1 (test): {part1(test_data)}")
    print(f"Part 2 (test): {part2(test_data)}")
