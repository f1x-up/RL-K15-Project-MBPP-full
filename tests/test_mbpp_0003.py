"""MBPP 3. Write a python function to identify non-prime numbers."""
import pytest

TASK_ID = 3
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('is_not_prime(1)', True, 'boundary', 'единица не простое число'),
    ('is_not_prime(9)', True, 'boundary', 'квадрат простого: граница перебора'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
