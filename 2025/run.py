#!/usr/bin/env python3
"""
Runner script for Advent of Code solutions.

Usage:
    python run.py DAY [--part PART] [--test] [--time]

Examples:
    python run.py 1              # Run day 1, part 1 with actual input
    python run.py 1 --part 2     # Run day 1, part 2 with actual input
    python run.py 1 --test       # Run day 1, part 1 with test input
    python run.py 1 -p 2 -t      # Run day 1, part 2 with test input (short flags)
    python run.py 1 --time       # Run with timing information
"""

import argparse
import importlib.util
import sys
import time
from pathlib import Path


def load_solution(day: int):
    """Load the solution module for the given day."""
    day_dir = Path(f"day{day:02d}")
    solution_file = day_dir / "solution.py"

    if not solution_file.exists():
        print(f"Error: Solution file not found at {solution_file}")
        sys.exit(1)

    spec = importlib.util.spec_from_file_location(f"day{day:02d}", solution_file)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    return module


def read_input(day: int, use_test: bool) -> str:
    """Read the input file for the given day."""
    day_dir = Path(f"day{day:02d}")
    input_file = day_dir / ("test_input.txt" if use_test else "input.txt")

    if not input_file.exists():
        print(f"Error: Input file not found at {input_file}")
        sys.exit(1)

    with open(input_file, "r") as f:
        return f.read()


def main():
    parser = argparse.ArgumentParser(description="Run Advent of Code solutions")
    parser.add_argument("day", type=int, help="Day number (1-25)")
    parser.add_argument(
        "-p", "--part",
        type=int,
        choices=[1, 2],
        default=1,
        help="Part number (1 or 2, default: 1)"
    )
    parser.add_argument(
        "-t", "--test",
        action="store_true",
        help="Use test input instead of actual input"
    )
    parser.add_argument(
        "--time",
        action="store_true",
        help="Show execution time"
    )

    args = parser.parse_args()

    if not 1 <= args.day <= 25:
        print("Error: Day must be between 1 and 25")
        sys.exit(1)

    # Load the solution module
    module = load_solution(args.day)

    # Get the appropriate function
    func_name = f"part{args.part}"
    if not hasattr(module, func_name):
        print(f"Error: Function '{func_name}' not found in solution")
        sys.exit(1)

    func = getattr(module, func_name)

    # Read the input
    input_type = "test" if args.test else "actual"
    data = read_input(args.day, args.test)

    # Run the solution
    print(f"Running Day {args.day}, Part {args.part} with {input_type} input...")
    print("-" * 60)

    start_time = time.time()
    result = func(data)
    elapsed = time.time() - start_time

    print(f"Result: {result}")

    if args.time:
        print(f"\nExecution time: {elapsed:.4f} seconds")


if __name__ == "__main__":
    main()
