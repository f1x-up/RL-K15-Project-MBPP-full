"""MBPP 86. Write a function to find nth centered hexagonal number."""
import pytest

TASK_ID = 86
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('centered_hexagonal_number(1)', 1, 'boundary', 'первый элемент'),
    ('centered_hexagonal_number(3)', 19, 'off_by_one', 'третий элемент'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
