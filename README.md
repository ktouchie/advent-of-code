# Advent of Code

My [Advent of Code](https://adventofcode.com) solutions in Python, with a small
`aoc` command to set up and run each day.

## Setup

```bash
poetry install
poetry run pre-commit install   # optional: lint and test before each commit
```

To download puzzle inputs automatically, copy `.env.example` to `.env` and
paste your session cookie into it (log in on adventofcode.com, open the
browser dev tools and copy the `session` cookie). Without it, paste inputs
into `inputs/<year>/<day>.txt` by hand.

## Daily workflow

```bash
poetry run aoc new            # set up today's puzzle (in December)
poetry run aoc new 5 -y 2025  # or a specific day and year
```

This creates `aoc/y2025/day05.py` and `tests/y2025/test_day05.py` from the
templates, an empty `examples/2025/05.txt` for the example input, and downloads
your real input to `inputs/2025/05.txt`. It never overwrites anything, so you
can rerun it to fill in whatever is missing. A new year needs no extra setup:
`aoc new` creates its folders too.

Then:

1. Paste the example from the puzzle text into `examples/2025/05.txt`.
2. Put the example's answer from the puzzle text into `EXAMPLE_ANSWERS` in
   `tests/y2025/test_day05.py`.
3. Fill in `aoc/y2025/day05.py` (see below).
4. Run it:

```bash
poetry run aoc run 5 -t        # both parts on the example
poetry run aoc run 5           # both parts on your real input
poetry run aoc run 5 -p 2 -t   # only part 2, on the example
poetry run aoc run 5 --time    # show how long each part takes
```

`-y` (`--year`) picks the year for both commands. It defaults to the latest
event (this year in December, else last year), so you only need it for past
years. If part 2 has a different example, save it as
`examples/2025/05_part2.txt`. `poetry run aoc new -h` and
`poetry run aoc run -h` list every option.

### Writing a solution

Each new day starts like this:

```python
from aoc.utils import lines


def parse(data: str) -> list[str]:
    return lines(data)


def part1(data: str) -> int | str:
    rows = parse(data)
    # Replace the line below with your solution and return the answer.
    raise NotImplementedError(f"({len(rows)} lines read)")
```

- `data` is the whole input file as a string.
- Put the input reading both parts share in `parse`. Swap `lines` for another
  helper from `aoc/utils.py` if it fits better, e.g. `grid(data)` for a grid of
  characters, or `ints(line)` to pull the numbers out of a line.
- Replace the `raise` line with your logic and `return` the answer. Add your
  own helper functions below as needed.
- Until then, `aoc run` shows `not solved yet (N lines read)`, which also
  confirms the input was read.

### Tests

Each day's test runs your solution on the example and compares it with the
answers in `EXAMPLE_ANSWERS`. A part is skipped while its answer is `None` or
while it still raises `NotImplementedError`, so unfinished days never block a
commit. Once filled in, `poetry run pytest` warns you if a later change (to
`aoc/utils.py`, say) breaks an old day.

## Layout

```
aoc/
├── cli.py           # the `aoc` command (new / run)
├── client.py        # downloads inputs
├── template.py      # the solution and test files `aoc new` creates
├── utils.py         # shared helpers: lines, ints, grid, DIRS4, UnionFind...
├── y2024/           # dayDD.py, or dayDD_part1.py + dayDD_part2.py
└── y2025/
examples/<year>/     # example inputs from the puzzle text (committed)
inputs/<year>/       # real inputs (gitignored: AoC asks not to share them)
tests/y<year>/       # test_dayDD.py: example answers for each day
```

A day can be one `dayDD.py` with `part1` and `part2`, or split into
`dayDD_part1.py` and `dayDD_part2.py`. Code shared between the two parts of a
split day goes in `dayDD_common.py`.

## Checks

The pre-commit hooks run black, isort, flake8, mypy (strict) and pytest. To
run them by hand:

```bash
poetry run black . && poetry run isort . && poetry run flake8 aoc tests && poetry run mypy && poetry run pytest
```
