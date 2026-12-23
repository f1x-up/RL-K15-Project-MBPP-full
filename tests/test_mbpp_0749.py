"""MBPP 749. Write a function to sort a given list of strings of numbers numerically."""
import pytest

TASK_ID = 749
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ("sort_numeric_strings(['-1', '-10', '2'])", [-10, -1, 2], 'incomplete', 'отрицательные числа'),
    ("sort_numeric_strings(['10', '9'])", [9, 10], 'boundary', 'числовой, а не строковый порядок'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
