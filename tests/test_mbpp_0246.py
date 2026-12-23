"""MBPP 246. Write a function for computing square roots using the babylonian method."""
import pytest

TASK_ID = 246
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('babylonian_squareroot(0)', 0.0, 'boundary', 'корень из нуля'),
    ('babylonian_squareroot(0.25)', 0.5, 'incomplete', 'число меньше единицы'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
