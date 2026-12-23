"""MBPP 483. Write a python function to find the first natural number whose factorial is divisible by x."""
import pytest

TASK_ID = 483
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('first_Factorial_Divisible_Number(6)', 3, 'incomplete', 'ответ меньше x'),
    ('first_Factorial_Divisible_Number(1)', 1, 'boundary', 'x = 1'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
