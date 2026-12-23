"""MBPP 770. Write a python function to find the sum of fourth power of first n odd natural numbers."""
import pytest

TASK_ID = 770
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('odd_Num_Sum(0)', 0, 'boundary', 'пустая сумма'),
    ('odd_Num_Sum(1)', 1, 'off_by_one', 'одно слагаемое'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
