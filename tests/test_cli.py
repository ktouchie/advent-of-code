from pathlib import Path

import pytest

from aoc import cli, client, paths
from aoc.template import SOLUTION_TEMPLATE


@pytest.fixture
def repo(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """Point every path at an empty temporary repo, with downloads disabled."""
    monkeypatch.setattr(paths, "ROOT", tmp_path)
    monkeypatch.setattr(paths, "PACKAGE", tmp_path / "aoc")
    monkeypatch.setattr(paths, "EXAMPLES", tmp_path / "examples")
    monkeypatch.setattr(paths, "INPUTS", tmp_path / "inputs")
    monkeypatch.setattr(paths, "TESTS", tmp_path / "tests")

    def no_download(year: int, day: int) -> str:
        raise client.InputError("downloads are off in tests")

    monkeypatch.setattr(client, "download_input", no_download)
    return tmp_path


def test_new_day_sets_up_a_new_year(repo: Path) -> None:
    cli.new_day(2030, 3)
    assert (repo / "aoc/y2030/__init__.py").exists()
    assert (repo / "examples/2030/03.txt").read_text() == ""
    solution = repo / "aoc/y2030/day03.py"
    assert "Advent of Code 2030, day 3" in solution.read_text()
    assert (repo / "tests/y2030/__init__.py").exists()
    assert (
        "from aoc.y2030.day03 import parse"
        in (repo / "tests/y2030/test_day03.py").read_text()
    )


def test_new_day_never_overwrites(repo: Path) -> None:
    cli.new_day(2030, 3)
    solution = repo / "aoc/y2030/day03.py"
    solution.write_text("my work")
    cli.new_day(2030, 3)
    assert solution.read_text() == "my work"


def test_template_is_valid_and_unsolved() -> None:
    namespace: dict[str, object] = {}
    exec(SOLUTION_TEMPLATE.format(year=2030, day=1), namespace)
    with pytest.raises(NotImplementedError, match="2 lines read"):
        namespace["part1"]("a\nb\n")  # type: ignore[operator]


def test_load_solver_finds_split_part_files() -> None:
    from aoc.y2024 import day03_part2, day05

    assert cli.load_solver(2024, 3, 2) is day03_part2.part2
    assert cli.load_solver(2024, 5, 2) is day05.part2


def test_load_solver_missing_day() -> None:
    with pytest.raises(SystemExit):
        cli.load_solver(2099, 1, 1)


def test_example_path_prefers_part_specific_file() -> None:
    assert paths.example_path(2024, 3, 2).name == "03_part2.txt"
    assert paths.example_path(2024, 3, 1).name == "03.txt"
