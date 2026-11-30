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

This creates `aoc/y2025/day05.py` from the template, an empty
`examples/2025/05.txt` for the example input, and downloads your real input to
`inputs/2025/05.txt`. It never overwrites anything. A new year needs no extra
setup: `aoc new` creates its folder too.

Then:

1. Paste the example from the puzzle text into `examples/2025/05.txt`.
2. Write `part1(data)` in `aoc/y2025/day05.py`. `data` is the input as a string.
3. Run it:

```bash
poetry run aoc run 5 -t        # both parts on the example
poetry run aoc run 5           # both parts on your real input
poetry run aoc run 5 -p 2 -t   # only part 2, on the example
poetry run aoc run 5 --time    # show how long each part takes
```

The year defaults to the latest event, so `-y` is only needed for past years.
If part 2 has a different example, save it as `examples/2025/05_part2.txt`.

## Layout

```
aoc/
├── cli.py           # the `aoc` command (new / run)
├── client.py        # downloads inputs
├── template.py      # the file `aoc new` creates for each day
├── utils.py         # shared helpers: lines, ints, grid, DIRS4, UnionFind...
├── y2024/           # dayDD.py, or dayDD_part1.py + dayDD_part2.py
└── y2025/
examples/<year>/     # example inputs from the puzzle text (committed)
inputs/<year>/       # real inputs (gitignored: AoC asks not to share them)
tests/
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
