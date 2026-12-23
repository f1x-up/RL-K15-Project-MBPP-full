"""MBPP 461. Write a python function to count the upper case characters in a given string."""
import pytest

TASK_ID = 461
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ("upper_ctr('ABC')", 3, 'incomplete', 'несколько заглавных подряд'),
    ("upper_ctr('aB')", 1, 'off_by_one', 'заглавная не на первом месте'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
