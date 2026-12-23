"""MBPP 889. Write a function to reverse each list in a given list of lists."""
import pytest

TASK_ID = 889
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('reverse_list_lists([[1, 3, 2]])', [[2, 3, 1]], 'incomplete', 'список не отсортирован'),
    ('reverse_list_lists([[]])', [[]], 'boundary', 'пустой вложенный список'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
