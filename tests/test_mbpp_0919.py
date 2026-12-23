"""MBPP 919. Write a python function to multiply all items in the list."""
import pytest

TASK_ID = 919
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('multiply_list([5])', 5, 'boundary', 'один элемент'),
    ('multiply_list([2, 0, 3])', 0, 'boundary', 'ноль среди множителей'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
