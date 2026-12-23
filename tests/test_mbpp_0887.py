"""MBPP 887. Write a python function to check whether the given number is odd or not using bitwise operator."""
import pytest

TASK_ID = 887
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('is_odd(0)', False, 'boundary', 'ноль'),
    ('is_odd(-3)', True, 'incomplete', 'отрицательное нечётное'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
