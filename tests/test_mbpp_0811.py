"""MBPP 811. Write a function to check if two lists of tuples are identical or not."""
import pytest

TASK_ID = 811
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('check_identical([], [])', True, 'boundary', 'пустые списки'),
    ('check_identical([(1, 2)], [(2, 1)])', False, 'incomplete', 'порядок внутри кортежа'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
