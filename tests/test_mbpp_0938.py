"""MBPP 938. Write a function to find three closest elements from three sorted arrays."""
import pytest

TASK_ID = 938
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('find_closet([1], [1], [1], 1, 1, 1)', (1, 1, 1), 'boundary', 'по одному элементу'),
    ('find_closet([1, 10], [10], [10], 2, 1, 1)', (10, 10, 10), 'off_by_one', 'ответ на последней позиции'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
