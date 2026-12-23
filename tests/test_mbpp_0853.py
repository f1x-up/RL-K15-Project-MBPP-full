"""MBPP 853. Write a python function to find sum of odd factors of a number."""
import pytest

TASK_ID = 853
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('sum_of_odd_Factors(1)', 1, 'boundary', 'единица'),
    ('sum_of_odd_Factors(9)', 13, 'boundary', 'квадрат простого: 1 + 3 + 9'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
