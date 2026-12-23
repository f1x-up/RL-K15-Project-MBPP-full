"""MBPP 386. Write a function to find out the minimum no of swaps required for bracket balancing in the given string."""
import pytest

TASK_ID = 386
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('swap_count("][")', 1, 'boundary', 'минимальная несбалансированная строка'),
    ('swap_count("]][[")', 3, 'incomplete', 'вложенный дисбаланс'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
