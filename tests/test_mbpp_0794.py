"""MBPP 794. Write a function that matches a string that has an 'a' followed by anything, ending in 'b'."""
import pytest

TASK_ID = 794
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('text_starta_endb("ab")', 'Found a match!', 'boundary', 'между a и b ничего нет'),
    ('text_starta_endb("ba")', 'Not matched!', 'incomplete', 'обратный порядок'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
