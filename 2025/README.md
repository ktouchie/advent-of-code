# Advent of Code 2025

## Quick Reference

### Set up a new day
```bash
python setup.py <day>
```

### Run solutions
```bash
python run.py <day> [options]

Options:
  -p, --part <1|2>   Which part to run (default: 1)
  -t, --test         Use test input
  --time             Show execution time
```

### Examples
```bash
python run.py 1              # Day 1, part 1, actual input
python run.py 1 -p 2         # Day 1, part 2, actual input
python run.py 1 -t           # Day 1, part 1, test input
python run.py 1 -p 2 -t      # Day 1, part 2, test input
python run.py 1 --time       # Day 1 with timing
```

## Daily Workflow

1. Set up: `python setup.py 5`
2. Add inputs to `day05/test_input.txt` and `day05/input.txt`
3. Code in `day05/solution.py`
4. Test: `python run.py 5 -t`
5. Run: `python run.py 5`
