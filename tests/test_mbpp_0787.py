"""MBPP 787. Write a function that matches a string that has an a followed by three 'b'."""
import pytest

TASK_ID = 787
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('text_match_three("abbb")', 'Found a match!', 'boundary', 'ровно три b'),
    ('text_match_three("abb")', 'Not matched!', 'off_by_one', 'на одну b меньше'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
