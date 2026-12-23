"""MBPP 451. Write a function to remove all whitespaces from the given string using regex."""
import pytest

TASK_ID = 451
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ("remove_whitespaces('a\\tb\\nc')", 'abc', 'incomplete', 'табуляция и перевод строки'),
    ("remove_whitespaces('')", '', 'boundary', 'пустая строка'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
