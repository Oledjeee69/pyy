from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class VideoRow:
    """Одна строка метрик из CSV (нужные для отчётов поля)."""

    title: str
    ctr: float
    retention_rate: float
