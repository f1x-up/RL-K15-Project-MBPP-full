"""MBPP 667. Write a python function to count number of vowels in the string."""
import pytest

TASK_ID = 667
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ("Check_Vow('AEI', 'AaEeIiOoUu')", 3, 'incomplete', 'заглавные гласные'),
    ("Check_Vow('', 'AaEeIiOoUu')", 0, 'boundary', 'пустая строка'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
