from __future__ import annotations

from collections.abc import Sequence
from typing import Protocol, runtime_checkable

from video_reports.models import VideoRow


@runtime_checkable
class Report(Protocol):
    """Контракт отчёта: по общему списку строк CSV строит таблицу для вывода."""

    @property
    def report_id(self) -> str:
        """Значение для аргумента --report."""
        ...

    def build(self, rows: Sequence[VideoRow]) -> tuple[tuple[str, ...], list[tuple[object, ...]]]:
        """Возвращает (заголовки, строки) для `tabulate`."""
        ...
