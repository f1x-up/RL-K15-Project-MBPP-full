"""MBPP 587. Write a function to convert a list to a tuple."""
import pytest

TASK_ID = 587
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('list_tuple([])', (), 'boundary', 'пустой список'),
    ('list_tuple([[1], 2])', ([1], 2), 'incomplete', 'вложенный список не раскрывается'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
