"""MBPP 543. Write a function to add two numbers and print number of digits of sum."""
import pytest

TASK_ID = 543
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('count_digits(0, 0)', 1, 'boundary', 'в числе 0 одна цифра'),
    ('count_digits(5, 5)', 2, 'boundary', 'перенос разряда: 10'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
