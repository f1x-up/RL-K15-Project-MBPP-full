"""MBPP 561. Write a function to assign with each element, its pair elements from other similar pairs in the given tuple."""
import pytest

TASK_ID = 561
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('assign_elements([(1, 1)])', {1: [1]}, 'boundary', 'пара из одинаковых элементов'),
    ('assign_elements([])', {}, 'boundary', 'пустой вход'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
