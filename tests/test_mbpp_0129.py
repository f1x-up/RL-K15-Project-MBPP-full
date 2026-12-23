"""MBPP 129. Write a function to calculate magic square."""
import pytest

TASK_ID = 129
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('magic_square_test([[1]])', True, 'boundary', 'квадрат 1 на 1'),
    ('magic_square_test([[2, 1, 3], [1, 3, 2], [3, 2, 1]])', False, 'incomplete', 'не сходится только побочная диагональ'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
