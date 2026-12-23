"""MBPP 269. Write a function to find the ascii value of a character."""
import pytest

TASK_ID = 269
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ("ascii_value(' ')", 32, 'boundary', 'пробел'),
    ("ascii_value('z')", 122, 'incomplete', 'строчная буква'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
