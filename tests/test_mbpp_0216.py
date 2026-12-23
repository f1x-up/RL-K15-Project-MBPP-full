"""MBPP 216. Write a function to check if a nested list is a subset of another nested list."""
import pytest

TASK_ID = 216
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('check_subset_list([[1], [2]], [[2], [1]])', True, 'incomplete', 'порядок не важен'),
    ('check_subset_list([[1]], [[1], [2]])', False, 'incomplete', 'входит только часть списков'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
