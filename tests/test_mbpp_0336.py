"""MBPP 336. Write a function to check whether the given month name contains 28 days or not."""
import pytest

TASK_ID = 336
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('check_monthnum("April")', False, 'incomplete', 'другой месяц'),
    ('check_monthnum("December")', False, 'boundary', 'последний месяц'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
