"""MBPP 101. Write a function to find the kth element in the given array."""
import pytest

TASK_ID = 101
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('kth_element([7, 8], 2, 1)', 7, 'boundary', 'первый элемент'),
    ('kth_element([4, 9, 6], 3, 3)', 6, 'boundary', 'последний элемент'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
