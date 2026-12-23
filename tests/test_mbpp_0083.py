"""MBPP 83. Write a python function to find the character made by adding all the characters of the given string."""
import pytest

TASK_ID = 83
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('get_Char("z")', 'z', 'boundary', 'сумма кратна 26'),
    ('get_Char("za")', 'a', 'boundary', 'переход через конец алфавита'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
