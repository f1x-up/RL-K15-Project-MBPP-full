"""MBPP 592. Write a python function to find sum of product of binomial co-efficients."""
import pytest

TASK_ID = 592
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('sum_Of_product(2)', 4, 'off_by_one', 'C(4, 1)'),
    ('sum_Of_product(5)', 210, 'incomplete', 'C(10, 4)'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
