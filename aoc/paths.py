"""Where every file lives, so nothing depends on the current directory."""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACKAGE = ROOT / "aoc"
INPUTS = ROOT / "inputs"  # real puzzle inputs: gitignored, never commit these
EXAMPLES = ROOT / "examples"  # example inputs copied from the puzzle text
TESTS = ROOT / "tests"


def solution_dir(year: int) -> Path:
    return PACKAGE / f"y{year}"


def test_dir(year: int) -> Path:
    return TESTS / f"y{year}"


def input_path(year: int, day: int) -> Path:
    return INPUTS / str(year) / f"{day:02d}.txt"


def example_path(year: int, day: int, part: int | None = None) -> Path:
    """`DD_partP.txt` if that part has its own example, else `DD.txt`."""
    folder = EXAMPLES / str(year)
    if part is not None:
        part_specific = folder / f"{day:02d}_part{part}.txt"
        if part_specific.exists():
            return part_specific
    return folder / f"{day:02d}.txt"


def read_example(year: int, day: int, part: int | None = None) -> str:
    return example_path(year, day, part).read_text()
