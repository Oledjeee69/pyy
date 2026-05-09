from __future__ import annotations

import argparse
import sys
from pathlib import Path

from tabulate import tabulate

from video_reports.csv_io import load_video_rows
from video_reports.exceptions import ReportNotFoundError
from video_reports.reports.registry import list_report_ids, resolve_report


def _parse_args(argv: list[str] | None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Отчёты по CSV с метриками YouTube-видео.",
    )
    parser.add_argument(
        "--files",
        nargs="+",
        required=True,
        metavar="PATH",
        help="Один или несколько CSV с колонками title, ctr, retention_rate, ...",
    )
    parser.add_argument(
        "--report",
        required=True,
        metavar="NAME",
        help=f"Тип отчёта. Сейчас: {', '.join(list_report_ids())}",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = _parse_args(argv)
    try:
        report = resolve_report(args.report)
    except ReportNotFoundError as e:
        print(str(e), file=sys.stderr)
        return 2

    paths = [Path(p) for p in args.files]
    try:
        rows = load_video_rows(paths)
    except FileNotFoundError as e:
        missing = getattr(e, "filename", None)
        name = missing if isinstance(missing, str) else str(e)
        print(f"Файл не найден: {name}", file=sys.stderr)
        return 1
    except OSError as e:
        print(f"Не удалось прочитать файл: {e}", file=sys.stderr)
        return 1
    except ValueError as e:
        print(str(e), file=sys.stderr)
        return 1

    headers, body = report.build(rows)
    print(tabulate(body, headers=list(headers), tablefmt="github"))
    return 0
