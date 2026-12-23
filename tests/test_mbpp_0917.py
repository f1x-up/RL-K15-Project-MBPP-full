"""MBPP 917. Write a function to find the sequences of one upper case letter followed by lower case letters."""
import pytest

TASK_ID = 917
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('text_uppercase_lowercase("Python")', 'Found a match!', 'incomplete', 'длинный хвост строчных букв'),
    ('text_uppercase_lowercase("python")', 'Not matched!', 'boundary', 'нет заглавной буквы'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
