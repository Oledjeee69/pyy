# Отчёты по CSV с метриками YouTube

Небольшой CLI: читает один или несколько CSV с колонками `title`, `ctr`, `retention_rate` и выводит в консоль таблицу отчёта через [tabulate](https://pypi.org/project/tabulate/). Логика отчётов вынесена в отдельные классы и регистрируется в `reports/registry.py` — новый тип добавляется реализацией контракта `Report` в `reports/protocol.py` и одной строкой в реестре.

## Пример запуска

Из корня репозитория (после установки пакета в виртуальное окружение):

```bash
pip install -e ".[dev]"
python -m video_reports --files examples/stats1.csv examples/stats2.csv --report clickbait
```

То же через entrypoint:

```bash
video-reports --files examples/stats1.csv examples/stats2.csv --report clickbait
```

Отчёт **clickbait**: строки с `ctr > 15` и `retention_rate < 40`, сортировка по убыванию `ctr`, колонки `title`, `ctr`, `retention_rate`.

## Для ревьюера

- Ошибки ввода: несуществующий файл → код `1`, неизвестный `--report` → `2`; некорректный набор аргументов обрабатывает `argparse` (код `2`).
- Тесты: `pytest`; линтер: `ruff check src tests`.
- В репозитории есть `.gitignore` и примеры `examples/stats1.csv`, `examples/stats2.csv`.
