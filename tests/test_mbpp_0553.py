"""MBPP 553. Write a function to convert the given tuple to a floating-point number."""
import pytest

TASK_ID = 553
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('tuple_to_float((0, 5))', 0.5, 'boundary', 'нулевая целая часть'),
    ('tuple_to_float((10, 25))', 10.25, 'incomplete', 'двузначная целая часть'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
