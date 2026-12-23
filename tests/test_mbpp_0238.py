"""MBPP 238. Write a python function to count number of non-empty substrings of a given string."""
import pytest

TASK_ID = 238
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('number_of_substrings("a")', 1, 'boundary', 'один символ'),
    ('number_of_substrings("")', 0, 'boundary', 'пустая строка'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
