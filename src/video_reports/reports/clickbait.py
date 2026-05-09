from __future__ import annotations

from collections.abc import Sequence

from video_reports.models import VideoRow


class ClickbaitReport:
    """Видео с высоким CTR и низким удержанием (потенциальный кликбейт)."""

    @property
    def report_id(self) -> str:
        return "clickbait"

    def build(self, rows: Sequence[VideoRow]) -> tuple[tuple[str, ...], list[tuple[object, ...]]]:
        picked = [r for r in rows if r.ctr > 15 and r.retention_rate < 40]
        picked.sort(key=lambda r: r.ctr, reverse=True)
        headers = ("title", "ctr", "retention_rate")
        body = [(r.title, r.ctr, r.retention_rate) for r in picked]
        return headers, body
