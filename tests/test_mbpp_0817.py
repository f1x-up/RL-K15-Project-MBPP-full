"""MBPP 817. Write a function to find numbers divisible by m or n from a list of numbers using lambda function."""
import pytest

TASK_ID = 817
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('div_of_nums([6], 2, 3)', [6], 'incomplete', 'делится на оба числа'),
    ('div_of_nums([0, 7], 2, 5)', [0], 'boundary', 'ноль делится на любое число'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
