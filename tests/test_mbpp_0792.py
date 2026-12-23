"""MBPP 792. Write a python function to count the number of lists in a given number of lists."""
import pytest

TASK_ID = 792
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('count_list([[], [1]])', 2, 'boundary', 'пустой список — тоже список'),
    ('count_list([])', 0, 'boundary', 'пустой вход'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
