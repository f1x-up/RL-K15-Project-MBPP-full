"""MBPP 426. Write a function to filter odd numbers using lambda function."""
import pytest

TASK_ID = 426
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('filter_oddnumbers([-3, 2])', [-3], 'incomplete', 'отрицательное нечётное'),
    ('filter_oddnumbers([])', [], 'boundary', 'пустой список'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
