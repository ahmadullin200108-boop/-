# Технический запрос к AI (цикл вайбкодинга, практика №12)

## Контекст проекта
CLI-приложение «Финансовый трекер»: учёт личных доходов и расходов.
Хранение — локальный JSON. Структура проекта: `main.py` (интерфейс),
`app/logic.py` (проверки), `app/storage.py` (JSON), `app/reports.py` (отчёты).
Контракт функции — в `docs/functions.md`, требования — в `docs/requirements.md`.

## Задача
Реализовать функцию `validate_amount(value: str) -> float` в `app/logic.py`
и вспомогательную `parse_date(value: str) -> datetime.date` по контрактам из docs/functions.md.
Покрыть их тестами в `tests/test_logic.py` (pytest, параметризованные проверки).

## Правила
- Python 3.10+, только стандартная библиотека + pytest.
- Ошибки — через `ValueError` с понятным сообщением.
- Побочных эффектов нет: функции чистые.

## Разрешено менять
- `app/logic.py`
- `tests/test_logic.py`

## Запрещено менять
- `main.py`, `app/storage.py`, `app/reports.py`, `app/plots.py`
- файлы `docs/`, `README.md`, `.gitignore`
- добавлять сторонние зависимости
