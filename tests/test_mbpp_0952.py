"""MBPP 952. Write a function to compute the value of ncr mod p."""
import pytest

TASK_ID = 952
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('nCr_mod_p(5, 5, 3)', 1, 'boundary', 'r = n'),
    ('nCr_mod_p(4, 2, 6)', 0, 'boundary', 'остаток равен нулю'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
