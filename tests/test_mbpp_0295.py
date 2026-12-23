"""MBPP 295. Write a function to return the sum of all divisors of a number."""
import pytest

TASK_ID = 295
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('sum_div(1)', 0, 'boundary', 'у единицы нет собственных делителей'),
    ('sum_div(16)', 15, 'incomplete', 'точный квадрат: корень учитывается один раз'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
