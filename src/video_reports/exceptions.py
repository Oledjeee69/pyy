from __future__ import annotations


class ReportNotFoundError(LookupError):
    """Запрошенный через --report тип отчёта не зарегистрирован."""

    def __init__(self, report: str, available: tuple[str, ...]) -> None:
        self.report = report
        self.available = available
        opts = ", ".join(available) if available else "(нет зарегистрированных отчётов)"
        super().__init__(f"Неизвестный отчёт {report!r}. Доступны: {opts}.")
