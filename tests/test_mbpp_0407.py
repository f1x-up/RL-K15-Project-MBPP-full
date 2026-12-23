"""MBPP 407. Write a function to create the next bigger number by rearranging the digits of a given number."""
import pytest

TASK_ID = 407
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('rearrange_bigger(1223)', 1232, 'incomplete', 'повторяющиеся цифры'),
    ('rearrange_bigger(321)', False, 'boundary', 'цифры уже по убыванию'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
