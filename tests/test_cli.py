from __future__ import annotations

from pathlib import Path

import pytest

from video_reports.cli import main


@pytest.fixture
def example_dir() -> Path:
    return Path(__file__).resolve().parent.parent / "examples"


def test_cli_clickbait_on_examples(capsys, example_dir: Path) -> None:
    s1 = example_dir / "stats1.csv"
    s2 = example_dir / "stats2.csv"
    code = main(["--files", str(s1), str(s2), "--report", "clickbait"])
    assert code == 0
    out = capsys.readouterr().out
    assert "Секрет который скрывают тимлиды" in out
    assert "title" in out.lower() or "Title" in out


def test_cli_unknown_report(capsys, example_dir: Path) -> None:
    s1 = example_dir / "stats1.csv"
    code = main(["--files", str(s1), "--report", "nope"])
    assert code == 2
    err = capsys.readouterr().err
    assert "Неизвестный отчёт" in err


def test_cli_missing_file(capsys, tmp_path: Path) -> None:
    missing = tmp_path / "missing.csv"
    code = main(["--files", str(missing), "--report", "clickbait"])
    assert code == 1
    err = capsys.readouterr().err
    assert "не найден" in err.lower()


@pytest.mark.parametrize(
    "argv_tail",
    [
        ["--report", "clickbait"],
        ["--files", "x.csv"],
    ],
)
def test_cli_argparse_requires_files_and_report(argv_tail: list[str]) -> None:
    with pytest.raises(SystemExit) as excinfo:
        main(argv_tail)
    assert excinfo.value.code == 2
