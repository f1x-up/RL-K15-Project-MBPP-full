"""MBPP 616. Write a function to perfom the modulo of tuple elements in the given two tuples."""
import pytest

TASK_ID = 616
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('tuple_modulo((-7,), (3,))', (2,), 'incomplete', 'остаток отрицательного числа в Python'),
    ('tuple_modulo((5, 9), (5, 3))', (0, 0), 'boundary', 'деление нацело'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
