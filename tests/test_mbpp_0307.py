"""MBPP 307. Write a function to get a colon of a tuple."""
import pytest

TASK_ID = 307
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('colon_tuplex((1, [2]), 1, 3)', (1, [2, 3]), 'incomplete', 'список уже не пуст'),
    ('colon_tuplex(([],), 0, 0)', ([0],), 'boundary', 'нулевые индекс и значение'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
