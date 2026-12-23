"""MBPP 702. Write a function to find the minimum number of elements that should be removed such that amax-amin<=k."""
import pytest

TASK_ID = 702
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('removals([1, 5, 9], 3, 0)', 2, 'boundary', 'k = 0'),
    ('removals([1, 2, 3], 3, 5)', 0, 'boundary', 'удалять ничего не нужно'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
