"""MBPP 570. Write a function to remove words from a given list of strings containing a character or string."""
import pytest

TASK_ID = 570
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ("remove_words(['ab cab x'], ['ab'])", ['x'], 'incomplete', 'подстрока внутри слова'),
    ("remove_words([], ['a'])", [], 'boundary', 'пустой список'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
