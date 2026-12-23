"""MBPP 621. Write a function to increment the numeric values in the given strings by k."""
import pytest

TASK_ID = 621
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('increment_numerics(["0", "a1"], 1)', ['1', 'a1'], 'boundary', 'ноль и смешанная строка'),
    ('increment_numerics([], 3)', [], 'boundary', 'пустой список'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
