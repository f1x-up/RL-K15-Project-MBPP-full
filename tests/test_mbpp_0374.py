"""MBPP 374. Write a function to print all permutations of a given string including duplicates."""
import pytest

TASK_ID = 374
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ("permute_string('a')", ['a'], 'boundary', 'один символ'),
    ("permute_string('xy')", ['xy', 'yx'], 'incomplete', 'другие буквы'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
