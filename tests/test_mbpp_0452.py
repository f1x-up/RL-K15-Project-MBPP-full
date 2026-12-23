"""MBPP 452. Write a function that gives loss amount if the given amount has loss else return none."""
import pytest

TASK_ID = 452
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('loss_amount(100, 100)', None, 'boundary', 'равные суммы: потери нет'),
    ('loss_amount(5, 6)', 1, 'off_by_one', 'разница в единицу'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
