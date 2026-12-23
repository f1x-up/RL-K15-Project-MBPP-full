"""MBPP 357. Write a function to find the maximum element of all the given tuple records."""
import pytest

TASK_ID = 357
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('find_max([(-5, -2)])', -2, 'incomplete', 'все числа отрицательные'),
    ('find_max([(3,)])', 3, 'boundary', 'один элемент'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
