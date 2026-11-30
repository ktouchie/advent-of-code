from aoc.paths import read_example
from aoc.y2025.day06 import part2


def test_part2_ignores_trailing_newline() -> None:
    # Downloaded inputs end with a newline, pasted ones often don't
    data = read_example(2025, 6).rstrip("\n")
    assert part2(data) == part2(data + "\n")
