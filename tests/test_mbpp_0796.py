"""MBPP 796. Write function to find the sum of all items in the given dictionary."""
import pytest

TASK_ID = 796
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('return_sum({})', 0, 'boundary', 'пустой словарь'),
    ("return_sum({'a': -5, 'b': 3})", -2, 'incomplete', 'отрицательное значение'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
