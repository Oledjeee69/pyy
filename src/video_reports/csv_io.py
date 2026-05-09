from __future__ import annotations

import csv
from collections.abc import Iterable
from pathlib import Path

from video_reports.models import VideoRow

REQUIRED_FIELDS = ("title", "ctr", "retention_rate")


def load_video_rows(paths: Iterable[str | Path]) -> list[VideoRow]:
    """Читает все переданные CSV и объединяет строки в один список (порядок: файлы, строки)."""
    rows: list[VideoRow] = []
    for raw_path in paths:
        path = Path(raw_path)
        with path.open(newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            if reader.fieldnames is None:
                msg = f"Файл пустой или без заголовка: {path}"
                raise ValueError(msg)
            missing = [c for c in REQUIRED_FIELDS if c not in reader.fieldnames]
            if missing:
                msg = f"В {path} нет колонок: {', '.join(missing)}"
                raise ValueError(msg)
            for record in reader:
                rows.append(
                    VideoRow(
                        title=record["title"],
                        ctr=float(record["ctr"]),
                        retention_rate=float(record["retention_rate"]),
                    )
                )
    return rows
