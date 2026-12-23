"""MBPP 736. Write a function to locate the left insertion point for a specified value in sorted order."""
import pytest

TASK_ID = 736
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('left_insertion([1, 2, 2, 3], 2)', 1, 'boundary', 'левая позиция среди равных'),
    ('left_insertion([], 5)', 0, 'boundary', 'пустой список'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
