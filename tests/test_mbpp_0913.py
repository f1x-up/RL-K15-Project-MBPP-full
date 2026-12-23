"""MBPP 913. Write a function to check for a number at the end of a string."""
import pytest

TASK_ID = 913
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ("end_num('a0')", True, 'boundary', 'ноль — тоже цифра'),
    ("end_num('7a')", False, 'incomplete', 'цифра не в конце'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
