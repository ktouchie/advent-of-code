"""Advent of Code 2024, day 1: https://adventofcode.com/2024/day/1"""

import io
from collections.abc import Sequence

import pandas as pd


def part1(data: str) -> int:
    _, _, total_difference = calculate_differences_sum(data)
    return total_difference


def part2(data: str) -> int:
    sorted_col1, sorted_col2, _ = calculate_differences_sum(data)
    return calculate_similarity_score(sorted_col1, sorted_col2)


def calculate_differences_sum(data: str) -> tuple[list[int], list[int], int]:
    # Load the data into a pandas DataFrame
    df = pd.read_csv(io.StringIO(data), sep=r"\s+", header=None, names=["col1", "col2"])

    # Sort each column
    sorted_col1 = df["col1"].sort_values().reset_index(drop=True)
    sorted_col2 = df["col2"].sort_values().reset_index(drop=True)

    # Calculate the differences between the corresponding sorted values
    differences = abs(sorted_col1 - sorted_col2)

    # Calculate the sum of all differences
    total_difference = int(differences.sum())

    return sorted_col1.tolist(), sorted_col2.tolist(), total_difference


def calculate_similarity_score(
    sorted_col1: Sequence[int], sorted_col2: Sequence[int]
) -> int:
    # Initialize similarity score
    similarity_score = 0

    # Count occurrences of each number in 2nd column
    counts_col2 = _count_occurrences(sorted_col2)

    # Calculate similarity score based on common elements
    for i in sorted_col1:
        if i in counts_col2:
            similarity_score += i * counts_col2[i]

    return similarity_score


def _count_occurrences(sorted_column: Sequence[int]) -> dict[int, int]:
    # Initialize counts dictionary
    counts = {}

    # Initialize current number and count
    current_num = sorted_column[0]
    current_count = 1

    # Count occurrences of each number in the sorted column
    for n in sorted_column[1:]:
        if n == current_num:
            current_count += 1
        else:
            counts[current_num] = current_count
            current_num = n
            current_count = 1

    # Add the last counted number to the dictionary
    counts[current_num] = current_count

    return counts
