from aoc.utils import DIRS8, UnionFind, blocks, grid, in_bounds, ints, lines, neighbours


def test_parsing() -> None:
    assert lines("a\nb\n") == ["a", "b"]
    assert blocks("a\nb\n\nc\n") == ["a\nb", "c"]
    assert ints("x=-3, y=12") == [-3, 12]
    assert grid("ab\ncd\n") == [["a", "b"], ["c", "d"]]


def test_grid_helpers() -> None:
    cells = grid("abc\ndef")
    assert in_bounds(cells, 1, 2)
    assert not in_bounds(cells, 2, 0)
    assert not in_bounds(cells, 0, -1)
    assert sorted(neighbours(cells, 0, 0)) == [(0, 1), (1, 0)]
    assert sorted(neighbours(cells, 0, 0, DIRS8)) == [(0, 1), (1, 0), (1, 1)]


def test_union_find() -> None:
    uf: UnionFind[str] = UnionFind()
    assert uf.union("a", "b")
    assert uf.union("c", "d")
    assert not uf.union("b", "a")
    assert uf.find("a") == uf.find("b") != uf.find("c")
    uf.find("e")
    assert sorted(map(sorted, uf.groups())) == [["a", "b"], ["c", "d"], ["e"]]
