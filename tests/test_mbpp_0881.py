"""MBPP 881. Write a function to find the sum of first even and odd number of a given list."""
import pytest

TASK_ID = 881
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('sum_even_odd([0, 3, 4])', 3, 'boundary', 'ноль — чётное число'),
    ('sum_even_odd([-3, -2, 5])', -5, 'incomplete', 'отрицательные числа'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
