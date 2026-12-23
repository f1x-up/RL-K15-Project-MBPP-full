"""MBPP 503. Write a function to add consecutive numbers of a given list."""
import pytest

TASK_ID = 503
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('add_consecutive_nums([5])', [], 'boundary', 'один элемент: пар нет'),
    ('add_consecutive_nums([-1, 1])', [0], 'incomplete', 'отрицательное число'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
