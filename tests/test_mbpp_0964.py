"""MBPP 964. Write a python function to check whether the length of the word is even or not."""
import pytest

TASK_ID = 964
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('word_len("a")', False, 'boundary', 'одна буква'),
    ('word_len("ab")', True, 'boundary', 'две буквы'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
