"""MBPP 342. Write a function to find the smallest range that includes at-least one element from each of the given arrays."""
import pytest

TASK_ID = 342
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('find_minimum_range([[1], [1]])', (1, 1), 'boundary', 'диапазон нулевой длины'),
    ('find_minimum_range([[1, 10], [9, 20]])', (9, 10), 'incomplete', 'оптимум не в начале'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
