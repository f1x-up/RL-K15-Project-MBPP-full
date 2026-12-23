"""MBPP 636. Write a python function to check if roots of a quadratic equation are reciprocal of each other or not."""
import pytest

TASK_ID = 636
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('Check_Solution(1, 0, -1)', 'No', 'incomplete', 'корни 1 и -1: произведение -1'),
    ('Check_Solution(3, 7, 3)', 'Yes', 'incomplete', 'другие коэффициенты'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
