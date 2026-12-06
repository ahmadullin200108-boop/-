"""Тесты проверки сумм и дат."""

from datetime import date

import pytest

from app.logic import parse_date, validate_amount


# --- validate_amount ---

@pytest.mark.parametrize(
    "value, expected",
    [
        ("100", 100.0),
        ("100,50", 100.5),
        ("100.50", 100.5),
        ("  100  ", 100.0),
        ("0", 0.0),
        ("0,01", 0.01),
    ],
)
def test_valid_amount(value, expected):
    assert validate_amount(value) == expected


@pytest.mark.parametrize(
    "value",
    ["", "   ", "abc", "-5", "-0,5", "10.20.30"],
)
def test_invalid_amount(value):
    with pytest.raises(ValueError):
        validate_amount(value)


# --- parse_date ---

def test_valid_date():
    assert parse_date("2026-12-01") == date(2026, 12, 1)


@pytest.mark.parametrize(
    "value",
    ["", "   ", "2026-02-29", "01.12.2026", "2026-13-01", "2026-00-10"],
)
def test_invalid_date(value):
    with pytest.raises(ValueError):
        parse_date(value)
