from __future__ import annotations

from pathlib import Path

import pytest

from video_reports.csv_io import load_video_rows
from video_reports.models import VideoRow


def test_load_merges_multiple_files_in_order(write_csv) -> None:
    p1 = write_csv(
        "a.csv",
        ["one,10,50,1,1,1\n", "two,11,51,1,1,1\n"],
    )
    p2 = write_csv(
        "b.csv",
        ["three,12,52,1,1,1\n"],
    )
    rows = load_video_rows([p1, p2])
    assert [r.title for r in rows] == ["one", "two", "three"]
    assert rows[0] == VideoRow("one", 10.0, 50.0)


def test_load_missing_file(tmp_path: Path) -> None:
    missing = tmp_path / "nope.csv"
    with pytest.raises(FileNotFoundError):
        load_video_rows([missing])


def test_load_missing_required_column(write_csv) -> None:
    bad = write_csv(
        "bad.csv",
        ["x,1,1\n"],
    )
    # перезаписываем без нужных колонок
    bad.write_text("a,b,c\n1,2,3\n", encoding="utf-8")
    with pytest.raises(ValueError, match="нет колонок"):
        load_video_rows([bad])
