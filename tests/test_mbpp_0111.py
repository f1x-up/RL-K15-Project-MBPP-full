"""MBPP 111. Write a function to find common elements in given nested lists. * list item * list item * list item * list item"""
import pytest

TASK_ID = 111
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('common_in_nested_lists([[1, 2], [2, 3]])', [2], 'boundary', 'два списка'),
    ('common_in_nested_lists([[1], [2]])', [], 'boundary', 'общих элементов нет'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
