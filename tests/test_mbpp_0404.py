"""MBPP 404. Write a python function to find the minimum of two numbers."""
import pytest

TASK_ID = 404
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('minimum(2, 1)', 1, 'incomplete', 'второе число меньше'),
    ('minimum(3, -3)', -3, 'incomplete', 'разные знаки'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
