"""MBPP 836. Write a function to find length of the subarray having maximum sum."""
import pytest

TASK_ID = 836
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('max_sub_array_sum([-5, -2, -9], 3)', 1, 'incomplete', 'все числа отрицательные'),
    ('max_sub_array_sum([2, -1, 3], 3)', 3, 'incomplete', 'отрицательное число внутри лучшего отрезка'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
