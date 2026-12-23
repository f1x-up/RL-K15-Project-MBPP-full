"""MBPP 803. Write a python function to check whether the given number is a perfect square or not."""
import pytest

TASK_ID = 803
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('is_Perfect_Square(1)', True, 'boundary', 'наименьший натуральный квадрат'),
    ('is_Perfect_Square((2**53 + 1)**2)', True, 'boundary', 'большое число: точности float не хватает'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
