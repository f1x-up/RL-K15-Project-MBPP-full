"""MBPP 515. Write a function to check if there is a subset with sum divisible by m."""
import pytest

TASK_ID = 515
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('modular_sum([3], 1, 1)', True, 'boundary', 'm = 1: делится любая сумма'),
    ('modular_sum([2, 2, 2], 3, 6)', True, 'incomplete', 'нужны все три одинаковых элемента'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
