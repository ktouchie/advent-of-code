#!/usr/bin/env python3
"""
Setup script for creating a new Advent of Code day.

Usage:
    python setup.py DAY

Example:
    python setup.py 5  # Creates day05 directory with template files
"""

import argparse
import sys
from pathlib import Path


SOLUTION_TEMPLATE = '''"""
Advent of Code 2025 - Day {day}
"""


def part1(data: str) -> int | str:
    """
    Solve part 1 of the puzzle.

    Args:
        data: The puzzle input as a string

    Returns:
        The solution to part 1
    """
    lines = data.strip().split('\\n')

    # Your solution here
    return 0


def part2(data: str) -> int | str:
    """
    Solve part 2 of the puzzle.

    Args:
        data: The puzzle input as a string

    Returns:
        The solution to part 2
    """
    lines = data.strip().split('\\n')

    # Your solution here
    return 0


if __name__ == "__main__":
    # Quick test when running the file directly
    with open("test_input.txt", "r") as f:
        test_data = f.read()

    print(f"Part 1 (test): {{part1(test_data)}}")
    print(f"Part 2 (test): {{part2(test_data)}}")
'''


def setup_day(day: int):
    """Set up the directory structure and files for a given day."""
    day_dir = Path(f"day{day:02d}")

    if day_dir.exists():
        print(f"Error: Directory {day_dir} already exists")
        response = input("Do you want to overwrite the solution.py template? (y/N): ")
        if response.lower() != 'y':
            print("Aborted.")
            return
    else:
        day_dir.mkdir(parents=True)
        print(f"Created directory: {day_dir}")

    # Create solution.py
    solution_file = day_dir / "solution.py"
    with open(solution_file, "w") as f:
        f.write(SOLUTION_TEMPLATE.format(day=day))
    print(f"Created: {solution_file}")

    # Create input files if they don't exist
    test_input = day_dir / "test_input.txt"
    if not test_input.exists():
        with open(test_input, "w") as f:
            f.write("# Paste your test input here\n")
        print(f"Created: {test_input}")

    actual_input = day_dir / "input.txt"
    if not actual_input.exists():
        with open(actual_input, "w") as f:
            f.write("# Paste your actual puzzle input here\n")
        print(f"Created: {actual_input}")

    print(f"\nDay {day} is ready! Edit the files in {day_dir} and then run:")
    print(f"  python run.py {day} --test")


def main():
    parser = argparse.ArgumentParser(description="Set up a new Advent of Code day")
    parser.add_argument("day", type=int, help="Day number (1-25)")

    args = parser.parse_args()

    if not 1 <= args.day <= 25:
        print("Error: Day must be between 1 and 25")
        sys.exit(1)

    setup_day(args.day)


if __name__ == "__main__":
    main()
