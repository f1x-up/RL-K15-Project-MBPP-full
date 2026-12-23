"""MBPP 105. Write a python function to count true booleans in the given list."""
import pytest

TASK_ID = 105
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('count([])', 0, 'boundary', 'пустой список'),
    ('count([False, True])', 1, 'off_by_one', 'True на последнем месте'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
