"""MBPP 603. Write a function to get a lucid number smaller than or equal to n."""
import pytest

TASK_ID = 603
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('get_ludic(1)', [1], 'boundary', 'наименьший n'),
    ('get_ludic(7)', [1, 2, 3, 5, 7], 'boundary', 'n само входит в ответ'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
