from __future__ import annotations

from pathlib import Path

import pytest


@pytest.fixture
def stats_header() -> str:
    return "title,ctr,retention_rate,views,likes,avg_watch_time\n"


@pytest.fixture
def write_csv(tmp_path: Path, stats_header: str):
    """Фабрика: пишет один CSV в tmp_path и возвращает путь."""

    def _write(name: str, lines: list[str]) -> Path:
        path = tmp_path / name
        path.write_text(stats_header + "".join(lines), encoding="utf-8")
        return path

    return _write
