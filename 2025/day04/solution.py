"""
Advent of Code 2025 - Day 4
"""

def part1(data: str) -> int | str:
    """
    Solve part 1 of the puzzle.

    Args:
        data: The puzzle input as a string

    Returns:
        The solution to part 1
    """
    lines = data.strip().split('\n')

    return len(collect_paper_rolls(parse_data(lines)))


def part2(data: str) -> int | str:
    """
    Solve part 2 of the puzzle.

    Args:
        data: The puzzle input as a string

    Returns:
        The solution to part 2
    """
    lines = data.strip().split('\n')

    return collect_paper_rolls_rec(parse_data(lines))

total_rolls_removed = 0

def parse_data(lines: list[str]) -> list[list[str]]:
    paper_grid: list[list[str]] = []
    for line in lines:
        paper_grid.append(list(line))
    return paper_grid

def collect_paper_rolls(paper_grid: list[list[str]]) -> list[tuple[int, int]]:
    rows = len(paper_grid)
    cols = len(paper_grid[0])

    neighbour_offsets = [
        (-1, -1), (-1, 0), (-1, 1),
        (0, -1), (0, 1),
        (1, -1), (1, 0), (1, 1),
    ]

    collected_paper_rolls = []

    for row in range(rows):
        for col in range(cols):
            if paper_grid[row][col] != '@':
                continue

            neighbour_count = 0

            for delta_row, delta_col in neighbour_offsets:
                neighbour_row, neighbour_col = row + delta_row, col + delta_col
                # Check to ensure neighbour isn't out of bounds
                if 0 <= neighbour_row < rows and 0 <= neighbour_col < cols:
                    if paper_grid[neighbour_row][neighbour_col] == '@':
                        neighbour_count += 1

            if neighbour_count < 4:
                collected_paper_rolls.append((row, col))

    return collected_paper_rolls

def update_grid(paper_grid: list[list[str]], removed_paper_rolls: list[tuple[int, int]]) -> list[list[str]]:
    rows = len(paper_grid)
    cols = len(paper_grid[0])
    new_grid = []
    for row in range(rows):
        new_row = []
        for col in range(cols):
            if (row, col) in removed_paper_rolls:
                new_row.append('.')
            else:
                new_row.append(paper_grid[row][col])
        new_grid.append(new_row)
    return new_grid

def collect_paper_rolls_rec(paper_grid: list[list[str]]) -> int:
    global total_rolls_removed
    removed_rolls = collect_paper_rolls(paper_grid)
    if len(removed_rolls) > 0:
        total_rolls_removed += len(removed_rolls)
        new_grid = update_grid(paper_grid, removed_rolls)
        collect_paper_rolls_rec(new_grid)
    return total_rolls_removed



if __name__ == "__main__":
    # Quick test when running the file directly
    with open("test_input.txt", "r") as f:
        test_data = f.read()

    print(f"Part 1 (test): {part1(test_data)}")
    print(f"Part 2 (test): {part2(test_data)}")
