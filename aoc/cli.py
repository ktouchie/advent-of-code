"""Command line: `aoc new` sets up a day, `aoc run` runs one.

    aoc new                 # today's puzzle (in December)
    aoc new 5 -y 2025       # a specific day
    aoc run 5               # both parts on your real input
    aoc run 5 -p 2 -t       # part 2 on the example input
    aoc run 5 --time        # show how long each part takes

Without Poetry's `aoc` script, use `python -m aoc ...` from the repo root.
"""

import argparse
import importlib
import importlib.util
import sys
import time
from collections.abc import Callable
from pathlib import Path

from aoc import client, paths
from aoc.template import SOLUTION_TEMPLATE, TEST_TEMPLATE

Solver = Callable[[str], object]


def latest_year() -> int:
    """The most recent year whose event has started."""
    today = client.now()
    return today.year if today.month == 12 else today.year - 1


def default_day() -> int | None:
    """Today's day number during December, else None."""
    today = client.now()
    return today.day if today.month == 12 and today.day <= 25 else None


def relative(path: Path) -> str:
    """A path as shown to the user: relative to the repo root."""
    return str(path.relative_to(paths.ROOT))


# --- aoc new -----------------------------------------------------------------


def new_day(year: int, day: int) -> None:
    """Create the solution, test, example and input files for a day.

    Never overwrites anything, so it's safe to run again.
    """
    for package in (paths.solution_dir(year), paths.test_dir(year)):
        if not package.exists():
            package.mkdir(parents=True)
            (package / "__init__.py").write_text(f'"""Advent of Code {year}."""\n')
            print(f"New year! Created {relative(package)}/")

    package = paths.solution_dir(year)
    solution = package / f"day{day:02d}.py"
    split_parts = list(package.glob(f"day{day:02d}_part*.py"))
    if solution.exists() or split_parts:
        print(f"Exists:  {relative(solution)}")
    else:
        solution.write_text(SOLUTION_TEMPLATE.format(year=year, day=day))
        print(f"Created: {relative(solution)}")

    # The test template imports from dayDD.py, so skip it for split days.
    test = paths.test_dir(year) / f"test_day{day:02d}.py"
    if test.exists():
        print(f"Exists:  {relative(test)}")
    elif not split_parts:
        test.write_text(TEST_TEMPLATE.format(year=year, day=day))
        print(f"Created: {relative(test)}  <- unit tests for your helpers")

    example = paths.example_path(year, day)
    if example.exists():
        print(f"Exists:  {relative(example)}")
    else:
        example.parent.mkdir(parents=True, exist_ok=True)
        example.touch()
        print(f"Created: {relative(example)}  <- paste the example input here")

    real = paths.input_path(year, day)
    if real.exists():
        print(f"Exists:  {relative(real)}")
    else:
        try:
            client.download_input(year, day)
            print(f"Downloaded: {relative(real)}")
        except client.InputError as error:
            print(f"No input yet: {error}")

    print(f"\nNext: aoc run {day} -y {year} -t")


# --- aoc run -----------------------------------------------------------------


def load_solver(year: int, day: int, part: int) -> Solver:
    """Find `partN` in `dayDD_partN.py`, falling back to `dayDD.py`."""
    base = f"aoc.y{year}.day{day:02d}"
    for name in (f"{base}_part{part}", base):
        try:
            found = importlib.util.find_spec(name) is not None
        except ModuleNotFoundError:  # the year's package doesn't exist
            found = False
        if found:
            solver: Solver | None = getattr(
                importlib.import_module(name), f"part{part}", None
            )
            if solver is not None:
                return solver
    sys.exit(f"No part{part}() found for {year} day {day}. Try: aoc new {day}")


def read_data(year: int, day: int, part: int, example: bool) -> str:
    if example:
        path = paths.example_path(year, day, part)
        if not path.exists() or not path.read_text().strip():
            sys.exit(f"Paste the example input into {relative(path)}")
        return path.read_text()
    try:
        return client.get_input(year, day)
    except client.InputError as error:
        sys.exit(str(error))


def run_day(year: int, day: int, parts: list[int], example: bool, timed: bool) -> None:
    print(f"{year} day {day}, {'example' if example else 'real'} input")
    for part in parts:
        solver = load_solver(year, day, part)
        data = read_data(year, day, part, example)
        start = time.perf_counter()
        try:
            answer = solver(data)
        except NotImplementedError as error:
            answer = f"not solved yet {error}".strip()
        elapsed = time.perf_counter() - start
        timing = f"  ({elapsed:.3f} s)" if timed else ""
        print(f"Part {part}: {answer}{timing}")


# --- Entry point -------------------------------------------------------------


def day_number(value: str) -> int:
    day = int(value)
    if not 1 <= day <= 25:
        raise argparse.ArgumentTypeError("day must be between 1 and 25")
    return day


YEAR_HELP = "default: the latest event (this year in December, else last year)"


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(prog="aoc", description="Advent of Code helper")
    commands = parser.add_subparsers(dest="command", required=True)

    new = commands.add_parser("new", help="set up a day (and a new year)")
    new.add_argument("day", type=day_number, nargs="?", help="default: today")
    new.add_argument("-y", "--year", type=int, default=latest_year(), help=YEAR_HELP)

    run = commands.add_parser("run", help="run a day's solution")
    run.add_argument("day", type=day_number, help="1-25")
    run.add_argument("-y", "--year", type=int, default=latest_year(), help=YEAR_HELP)
    run.add_argument("-p", "--part", type=int, choices=[1, 2], help="default: both")
    run.add_argument("-t", "--test", action="store_true", help="use the example")
    run.add_argument("--time", action="store_true", help="show execution time")

    args = parser.parse_args(argv)
    if args.command == "new":
        day = args.day or default_day()
        if day is None:
            parser.error("give a day number (no puzzle unlocks today)")
        new_day(args.year, day)
    else:
        parts = [args.part] if args.part else [1, 2]
        run_day(args.year, args.day, parts, args.test, args.time)
