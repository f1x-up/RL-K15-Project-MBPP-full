"""MBPP 742. Write a function to caluclate the area of a tetrahedron."""
import pytest

TASK_ID = 742
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('area_tetrahedron(1)', 1.7320508075688772, 'boundary', 'единичное ребро'),
    ('area_tetrahedron(2)', 6.928203230275509, 'incomplete', 'чётное ребро'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
