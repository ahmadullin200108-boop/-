"""Проверка и парсинг входных данных финансового трекера."""

from datetime import datetime


def validate_amount(value: str) -> float:
    """Проверить строку с суммой и преобразовать в неотрицательное число.

    Запятая считается разделителем дробной части.

    Raises:
        ValueError: если строка пустая, не является числом или сумма отрицательная.
    """
    if not value or not value.strip():
        raise ValueError("Сумма обязательна")

    normalized = value.strip().replace(",", ".")

    try:
        amount = float(normalized)
    except ValueError as exc:
        raise ValueError("Сумма должна быть числом") from exc

    if amount < 0:
        raise ValueError("Сумма не может быть отрицательной")

    return amount


def parse_date(value: str) -> datetime.date:
    """Проверить строку с датой в формате YYYY-MM-DD и вернуть datetime.date.

    Raises:
        ValueError: если строка пустая или дата некорректна.
    """
    if not value or not value.strip():
        raise ValueError("Дата обязательна")

    try:
        return datetime.strptime(value.strip(), "%Y-%m-%d").date()
    except ValueError as exc:
        raise ValueError("Дата должна быть в формате YYYY-MM-DD") from exc
