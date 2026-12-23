"""MBPP 474. Write a function to replace characters in a string."""
import pytest

TASK_ID = 474
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('replace_char("aaa", \'a\', \'b\')', 'bbb', 'incomplete', 'заменяются все вхождения'),
    ('replace_char("Aa", \'a\', \'b\')', 'Ab', 'boundary', 'регистр важен'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
