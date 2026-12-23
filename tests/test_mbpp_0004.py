"""MBPP 4. Write a function to find the largest integers from a given list of numbers using heap queue algorithm."""
import pytest

TASK_ID = 4
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('heap_queue_largest([1], 1)', [1], 'boundary', 'один элемент'),
    ('heap_queue_largest([5, 5, 2], 2)', [5, 5], 'incomplete', 'повторы сохраняются'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
