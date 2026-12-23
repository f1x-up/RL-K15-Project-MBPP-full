"""MBPP 12. Write a function to sort a given matrix in ascending order according to the sum of its rows."""
import pytest

TASK_ID = 12
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('sort_matrix([[3], [1]])', [[1], [3]], 'boundary', 'строки длины 1'),
    ('sort_matrix([[1], [2, -5]])', [[2, -5], [1]], 'incomplete', 'сумма строки отрицательная'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
