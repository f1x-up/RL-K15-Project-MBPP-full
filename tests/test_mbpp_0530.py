"""MBPP 530. Write a function to find the ration of negative numbers in an array of integers."""
import pytest

TASK_ID = 530
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('negative_count([0, -1])', 0.5, 'boundary', 'ноль не отрицательный'),
    ('negative_count([1])', 0.0, 'boundary', 'отрицательных нет'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
