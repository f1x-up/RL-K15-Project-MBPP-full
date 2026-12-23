"""MBPP 652. Write a function to flatten the given tuple matrix into the tuple list with each tuple representing each column."""
import pytest

TASK_ID = 652
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('matrix_to_list([[(1, 2)]])', '[(1,), (2,)]', 'boundary', 'одна пара'),
    ('matrix_to_list([[(1, 2)], [(3, 4)]])', '[(1, 3), (2, 4)]', 'incomplete', 'по одной паре в строке'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
