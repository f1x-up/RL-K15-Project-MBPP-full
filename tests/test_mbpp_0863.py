"""MBPP 863. Write a function to find the length of the longest sub-sequence such that elements in the subsequences are consecutive integers."""
import pytest

TASK_ID = 863
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('find_longest_conseq_subseq([5], 1)', 1, 'boundary', 'один элемент'),
    ('find_longest_conseq_subseq([-1, 0, 1], 3)', 3, 'incomplete', 'переход через ноль'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
