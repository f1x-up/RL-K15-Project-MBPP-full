"""MBPP 383. Write a python function to toggle all odd bits of a given number."""
import pytest

TASK_ID = 383
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('even_bit_toggle_number(1)', 0, 'boundary', 'единственный бит гасится'),
    ('even_bit_toggle_number(2)', 3, 'off_by_one', 'включается нулевой бит'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
