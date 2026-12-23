"""MBPP 876. Write a python function to find lcm of two positive integers."""
import pytest

TASK_ID = 876
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('lcm(5, 5)', 5, 'boundary', 'равные числа'),
    ('lcm(6, 4)', 12, 'incomplete', 'первое число больше'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
