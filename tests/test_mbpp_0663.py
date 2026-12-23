"""MBPP 663. Write a function to find the largest possible value of k such that k modulo x is y."""
import pytest

TASK_ID = 663
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('find_max_val(10, 5, 0)', 10, 'boundary', 'нулевой остаток, ответ равен n'),
    ('find_max_val(14, 10, 5)', 5, 'off_by_one', 'n чуть меньше следующего подходящего 15'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
