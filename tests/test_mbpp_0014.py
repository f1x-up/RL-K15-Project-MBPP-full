"""MBPP 14. Write a python function to find the volume of a triangular prism."""
import pytest

TASK_ID = 14
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('find_Volume(1, 1, 1)', 0.5, 'boundary', 'дробный ответ'),
    ('find_Volume(3, 5, 1)', 7.5, 'incomplete', 'нечётное произведение'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
