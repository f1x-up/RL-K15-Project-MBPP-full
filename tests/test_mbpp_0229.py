"""MBPP 229. Write a function to re-arrange the elements of the given array so that all negative elements appear before positive ones."""
import pytest

TASK_ID = 229
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('re_arrange_array([5, -1], 2)', [-1, 5], 'boundary', 'минимальный массив, порядок однозначен'),
    ('re_arrange_array([4, 4, -2, 4], 4)', [-2, 4, 4, 4], 'incomplete', 'повторы'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
