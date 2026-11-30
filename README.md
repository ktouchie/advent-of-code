# Advent of Code

This repository contains solutions for Advent of Code challenges, organized by year.

## Structure

```
advent-of-code/
├── 2025/
│   ├── day01/
│   │   ├── solution.py      # Your solution code
│   │   ├── input.txt        # Actual puzzle input
│   │   └── test_input.txt   # Test/example input
│   ├── day02/
│   │   └── ...
│   ├── run.py               # Script to run solutions
│   └── setup.py             # Script to set up new days
├── aoc_2024/
│   └── ... (2024 solutions, pytest-based)
└── README.md
```

## Quick Start

### Setting Up a New Day

From within a year directory (e.g., `2025/`), run:

```bash
python setup.py <day>
```

Example:
```bash
cd 2025
python setup.py 1  # Sets up day01 with template files
```

This creates:
- `day01/solution.py` - Template with `part1()` and `part2()` functions
- `day01/input.txt` - Place for your actual puzzle input
- `day01/test_input.txt` - Place for test/example input

### Running Solutions

From within a year directory, use the `run.py` script:

```bash
python run.py <day> [options]
```

**Options:**
- `-p, --part <1|2>` - Which part to run (default: 1)
- `-t, --test` - Use test input instead of actual input
- `--time` - Show execution time

**Examples:**
```bash
# Run day 1, part 1 with actual input
python run.py 1

# Run day 1, part 2 with actual input
python run.py 1 --part 2

# Run day 1, part 1 with test input
python run.py 1 --test

# Run day 1, part 2 with test input (short flags)
python run.py 1 -p 2 -t

# Run with timing information
python run.py 1 --time
```

## Workflow

1. **Set up the day:**
   ```bash
   python setup.py 5
   ```

2. **Add your inputs:**
   - Copy the test input from the problem into `day05/test_input.txt`
   - Copy your actual input into `day05/input.txt`

3. **Write your solution:**
   - Edit `day05/solution.py`
   - Implement `part1()` function first
   - Test with: `python run.py 5 --test`

4. **Test with actual input:**
   ```bash
   python run.py 5
   ```

5. **Continue to part 2:**
   - Implement `part2()` function
   - Test with: `python run.py 5 -p 2 -t`
   - Run with actual input: `python run.py 5 -p 2`

## Solution Template

Each day's `solution.py` follows this structure:

```python
def part1(data: str) -> int | str:
    """Solve part 1 of the puzzle."""
    lines = data.strip().split('\n')
    # Your solution here
    return 0

def part2(data: str) -> int | str:
    """Solve part 2 of the puzzle."""
    lines = data.strip().split('\n')
    # Your solution here
    return 0
```

Both functions receive the input as a string and return the answer (int or str).

## Tips

- Start with the test input to verify your logic
- Use `--time` flag to optimize performance
- Part 2 often builds on part 1, so structure your code to be reusable
- Each day's solution is independent - import common utilities as needed

## Adding New Years

Create a new year directory and copy the `run.py` and `setup.py` scripts:

```bash
mkdir 2026
cp 2025/run.py 2025/setup.py 2026/
cd 2026
```

Then update the year reference in the solution template within `setup.py`.
