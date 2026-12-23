"""MBPP 328. Write a function to rotate a given list by specified number of items to the left direction."""
import pytest

TASK_ID = 328
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('rotate_left([7, 8, 9], 1, 1)', [8, 9, 7], 'off_by_one', 'минимальный сдвиг'),
    ('rotate_left([1, 2, 3, 4], 0, 0)', [1, 2, 3, 4], 'boundary', 'нулевой сдвиг не меняет список'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
