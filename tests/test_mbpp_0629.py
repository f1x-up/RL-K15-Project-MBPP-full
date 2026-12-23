"""MBPP 629. Write a python function to find even numbers from a mixed list."""
import pytest

TASK_ID = 629
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('Split([-2, 3])', [-2], 'incomplete', 'отрицательное чётное'),
    ('Split([1])', [], 'boundary', 'чётных нет'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
