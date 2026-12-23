"""MBPP 256. Write a python function to count the number of prime numbers less than a given non-negative number."""
import pytest

TASK_ID = 256
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('count_Primes_nums(2)', 0, 'boundary', 'строго меньше 2 простых нет'),
    ('count_Primes_nums(3)', 1, 'off_by_one', 'граница не включается'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
