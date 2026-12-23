"""MBPP 835. Write a python function to find the slope of a line."""
import pytest

TASK_ID = 835
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('slope(0, 0, 2, 4)', 2, 'boundary', 'прямая через начало координат'),
    ('slope(3, 1, 1, 5)', -2, 'incomplete', 'x2 меньше x1'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
