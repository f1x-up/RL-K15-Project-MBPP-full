"""MBPP 106. Write a function to add the given list to the given tuples."""
import pytest

TASK_ID = 106
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('add_lists([], (1,))', (1,), 'boundary', 'пустой список'),
    ('add_lists([3], ())', (3,), 'boundary', 'пустой кортеж'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
