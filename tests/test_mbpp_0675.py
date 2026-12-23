"""MBPP 675. Write a function to add two integers. however, if the sum is between the given range it will return 20."""
import pytest

TASK_ID = 675
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('sum_nums(1, 1, 5, 9)', 2, 'incomplete', 'сумма ниже диапазона'),
    ('sum_nums(3, 3, 5, 9)', 20, 'incomplete', 'сумма внутри диапазона'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
