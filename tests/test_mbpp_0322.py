"""MBPP 322. Write a function to find all index positions of the minimum values in a given list."""
import pytest

TASK_ID = 322
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('position_min([5])', [0], 'boundary', 'один элемент'),
    ('position_min([2, 1, 1])', [1, 2], 'off_by_one', 'минимум на последней позиции'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
