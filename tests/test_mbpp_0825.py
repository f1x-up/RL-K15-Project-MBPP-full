"""MBPP 825. Write a python function to access multiple elements of specified index from a given list."""
import pytest

TASK_ID = 825
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('access_elements([10, 20, 30], [2, 0])', [30, 10], 'incomplete', 'индексы не по порядку'),
    ('access_elements([1], [])', [], 'boundary', 'нет индексов'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
