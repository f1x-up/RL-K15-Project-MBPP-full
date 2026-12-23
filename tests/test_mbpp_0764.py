"""MBPP 764. Write a python function to count numeric values in a given string."""
import pytest

TASK_ID = 764
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ("number_ctr('')", 0, 'boundary', 'пустая строка'),
    ("number_ctr('a09')", 2, 'boundary', 'крайние цифры 0 и 9'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
