from __future__ import annotations

import pytest

from video_reports.exceptions import ReportNotFoundError
from video_reports.reports.registry import list_report_ids, resolve_report


def test_resolve_clickbait() -> None:
    r = resolve_report("clickbait")
    assert r.report_id == "clickbait"


def test_list_reports_contains_clickbait() -> None:
    assert "clickbait" in list_report_ids()


def test_resolve_unknown() -> None:
    with pytest.raises(ReportNotFoundError) as exc:
        resolve_report("unknown")
    assert exc.value.report == "unknown"
    assert "clickbait" in exc.value.available
