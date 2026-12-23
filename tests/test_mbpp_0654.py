"""MBPP 654. Write a function to find the perimeter of a rectangle."""
import pytest

TASK_ID = 654
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('rectangle_perimeter(3, 3)', 12, 'boundary', 'квадрат'),
    ('rectangle_perimeter(1, 7)', 16, 'incomplete', 'ширина больше длины'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
