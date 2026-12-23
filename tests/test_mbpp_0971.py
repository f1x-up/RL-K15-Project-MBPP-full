"""MBPP 971. Write a function to find the maximum number of segments of lengths a, b and c that can be formed from n."""
import pytest

TASK_ID = 971
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('maximum_segments(3, 1, 1, 1)', 3, 'boundary', 'все отрезки равны'),
    ('maximum_segments(5, 5, 4, 3)', 1, 'incomplete', 'подходит только один отрезок'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
