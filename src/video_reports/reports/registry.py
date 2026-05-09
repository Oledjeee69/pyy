from __future__ import annotations

from typing import Final

from video_reports.exceptions import ReportNotFoundError
from video_reports.reports.clickbait import ClickbaitReport
from video_reports.reports.protocol import Report

_CLICKBAIT = ClickbaitReport()
_REGISTRY: Final[dict[str, Report]] = {
    _CLICKBAIT.report_id: _CLICKBAIT,
}


def list_report_ids() -> tuple[str, ...]:
    return tuple(sorted(_REGISTRY))


def resolve_report(report_id: str) -> Report:
    try:
        return _REGISTRY[report_id]
    except KeyError as e:
        raise ReportNotFoundError(report_id, list_report_ids()) from e
