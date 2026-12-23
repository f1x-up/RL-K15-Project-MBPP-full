"""MBPP 366. Write a python function to find the largest product of the pair of adjacent elements from a given list of integers."""
import pytest

TASK_ID = 366
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('adjacent_num_product([-1, 2])', -2, 'incomplete', 'наибольшее произведение отрицательно'),
    ('adjacent_num_product([-5, -6, 2])', 30, 'incomplete', 'произведение двух отрицательных'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
