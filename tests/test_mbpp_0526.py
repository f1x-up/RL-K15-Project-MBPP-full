"""MBPP 526. Write a python function to capitalize first and last letters of each word of a given string."""
import pytest

TASK_ID = 526
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('capitalize_first_last_letters("a")', 'A', 'boundary', 'слово из одной буквы'),
    ('capitalize_first_last_letters("hi you")', 'HI YoU', 'incomplete', 'несколько слов'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
