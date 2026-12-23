"""MBPP 120. Write a function to find the maximum product from the pairs of tuples within a given list."""
import pytest

TASK_ID = 120
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('max_product_tuple([(-2, -3), (1, 4)])', 6, 'incomplete', 'два отрицательных множителя'),
    ('max_product_tuple([(-5, 2), (3, 1)])', 3, 'incomplete', 'отрицательное произведение не наибольшее'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
