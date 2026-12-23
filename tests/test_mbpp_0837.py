"""MBPP 837. Write a python function to find the cube sum of first n odd natural numbers."""
import pytest

TASK_ID = 837
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('cube_Sum(0)', 0, 'boundary', 'пустая сумма'),
    ('cube_Sum(1)', 1, 'off_by_one', 'одно слагаемое'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
