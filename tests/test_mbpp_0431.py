"""MBPP 431. Write a function that takes two lists and returns true if they have at least one common element."""
import pytest

TASK_ID = 431
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('common_element([[1]], [[1]])', True, 'incomplete', 'нехешируемые элементы'),
    ('common_element([3, 1], [2, 1])', True, 'off_by_one', 'общий элемент последний в обоих списках'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
