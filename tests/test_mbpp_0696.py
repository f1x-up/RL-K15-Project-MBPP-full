"""MBPP 696. Write a function to zip two given lists of lists."""
import pytest

TASK_ID = 696
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('zip_list([], [])', [], 'boundary', 'пустые списки'),
    ('zip_list([[]], [[1]])', [[1]], 'boundary', 'пустой вложенный список'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
