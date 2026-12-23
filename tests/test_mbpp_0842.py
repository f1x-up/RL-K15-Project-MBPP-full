"""MBPP 842. Write a function to find the number which occurs for odd number of times in the given array."""
import pytest

TASK_ID = 842
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('get_odd_occurence([7], 1)', 7, 'boundary', 'один элемент'),
    ('get_odd_occurence([1, 1, 2], 3)', 2, 'off_by_one', 'ответ на последней позиции'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
