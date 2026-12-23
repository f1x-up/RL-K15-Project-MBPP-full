"""MBPP 637. Write a function to check whether the given amount has no profit and no loss"""
import pytest

TASK_ID = 637
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('noprofit_noloss(0, 0)', True, 'boundary', 'нулевые суммы'),
    ('noprofit_noloss(100, 99)', False, 'off_by_one', 'разница в единицу'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
