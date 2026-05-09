from __future__ import annotations

import pytest

from video_reports.models import VideoRow
from video_reports.reports.clickbait import ClickbaitReport


@pytest.mark.parametrize(
    ("title", "ctr", "retention", "expected_in_report"),
    [
        ("ok", 20.0, 30.0, True),
        ("ctr at 15 excluded", 15.0, 30.0, False),
        ("ctr just above 15", 15.1, 30.0, True),
        ("ret at 40 excluded", 20.0, 40.0, False),
        ("ret just below 40", 20.0, 39.9, True),
        ("low ctr", 10.0, 30.0, False),
        ("high retention", 20.0, 50.0, False),
    ],
)
def test_clickbait_filter_boundaries(
    title: str,
    ctr: float,
    retention: float,
    expected_in_report: bool,
) -> None:
    report = ClickbaitReport()
    rows = [VideoRow(title=title, ctr=ctr, retention_rate=retention)]
    _, body = report.build(rows)
    assert (len(body) == 1) is expected_in_report


def test_clickbait_sorts_by_ctr_descending() -> None:
    report = ClickbaitReport()
    rows = [
        VideoRow("b", 18.0, 30.0),
        VideoRow("a", 22.0, 25.0),
        VideoRow("c", 20.0, 35.0),
    ]
    _, body = report.build(rows)
    assert [r[0] for r in body] == ["a", "c", "b"]
    assert [r[1] for r in body] == [22.0, 20.0, 18.0]


def test_clickbait_columns() -> None:
    report = ClickbaitReport()
    headers, body = report.build([VideoRow("x", 99.0, 10.0)])
    assert headers == ("title", "ctr", "retention_rate")
    assert body == [("x", 99.0, 10.0)]
