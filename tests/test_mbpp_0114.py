"""MBPP 114. Write a function to assign frequency to each tuple in the given tuple list."""
import pytest

TASK_ID = 114
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('assign_freq([])', '[]', 'boundary', 'пустой список'),
    ('assign_freq([(1,)])', '[(1, 1)]', 'boundary', 'один кортеж'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
