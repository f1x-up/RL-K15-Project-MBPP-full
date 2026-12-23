"""MBPP 258. Write a function to find number of odd elements in the given list using lambda function."""
import pytest

TASK_ID = 258
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('count_odd([-3, 2])', 1, 'incomplete', 'отрицательное нечётное'),
    ('count_odd([])', 0, 'boundary', 'пустой список'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
