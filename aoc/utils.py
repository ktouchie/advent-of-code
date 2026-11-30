"""Helpers shared by every day. Import what you need, e.g.
`from aoc.utils import lines, grid, DIRS4`."""

import re
from collections.abc import Iterator, Sequence

# --- Parsing -----------------------------------------------------------------


def lines(data: str) -> list[str]:
    """Input as a list of lines, without the trailing newline."""
    return data.strip().split("\n")


def blocks(data: str) -> list[str]:
    """Input split on blank lines, for inputs with several sections."""
    return data.strip().split("\n\n")


def ints(text: str) -> list[int]:
    """Every integer in `text`, negatives included: "x=-3, y=12" -> [-3, 12]."""
    return [int(n) for n in re.findall(r"-?\d+", text)]


def grid(data: str) -> list[list[str]]:
    """Input as a grid of characters, indexed `grid[row][col]`."""
    return [list(line) for line in lines(data)]


# --- Grids -------------------------------------------------------------------
# Directions are (row_delta, col_delta). Row 0 is the top of the grid.

UP, DOWN, LEFT, RIGHT = (-1, 0), (1, 0), (0, -1), (0, 1)
DIRS4 = [UP, RIGHT, DOWN, LEFT]  # clockwise, no diagonals
DIAGONALS = [(-1, -1), (-1, 1), (1, -1), (1, 1)]
DIRS8 = DIRS4 + DIAGONALS  # every neighbour, diagonals included


def in_bounds(grid: Sequence[Sequence[object]], row: int, col: int) -> bool:
    """True if (row, col) is inside the grid."""
    return 0 <= row < len(grid) and 0 <= col < len(grid[0])


def neighbours(
    grid: Sequence[Sequence[object]],
    row: int,
    col: int,
    dirs: Sequence[tuple[int, int]] = DIRS4,
) -> Iterator[tuple[int, int]]:
    """In-bounds (row, col) next to a cell. Pass `dirs=DIRS8` for diagonals."""
    for d_row, d_col in dirs:
        if in_bounds(grid, row + d_row, col + d_col):
            yield row + d_row, col + d_col


def print_grid(
    grid: Sequence[Sequence[str]],
    highlight: set[tuple[int, int]] | None = None,
    mark: str = "X",
) -> None:
    """Print a grid for debugging, drawing `mark` on the `highlight` cells."""
    highlight = highlight or set()
    for row, cells in enumerate(grid):
        print(
            "".join(
                mark if (row, col) in highlight else cell
                for col, cell in enumerate(cells)
            )
        )


# --- Grouping ----------------------------------------------------------------


class UnionFind[T]:
    """Tracks which items are connected. `union(a, b)` links two items and
    `find(a) == find(b)` checks if they're in the same group. Use it for
    "join these pairs, then count or size the groups" puzzles."""

    def __init__(self) -> None:
        self.parent: dict[T, T] = {}

    def find(self, item: T) -> T:
        """The group's representative item. Unseen items are their own group."""
        self.parent.setdefault(item, item)
        root = item
        while self.parent[root] != root:
            root = self.parent[root]
        while self.parent[item] != root:  # shorten the path for next time
            self.parent[item], item = root, self.parent[item]
        return root

    def union(self, a: T, b: T) -> bool:
        """Join the groups of a and b. False if they were already joined."""
        root_a, root_b = self.find(a), self.find(b)
        if root_a == root_b:
            return False
        self.parent[root_b] = root_a
        return True

    def groups(self) -> list[set[T]]:
        """Every group seen so far, as sets of items."""
        result: dict[T, set[T]] = {}
        for item in list(self.parent):
            result.setdefault(self.find(item), set()).add(item)
        return list(result.values())
