"""MBPP 224. Write a python function to count set bits of a given number."""
import pytest

TASK_ID = 224
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('count_Set_Bits(0)', 0, 'boundary', 'ноль'),
    ('count_Set_Bits(7)', 3, 'incomplete', 'все биты единичные'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
