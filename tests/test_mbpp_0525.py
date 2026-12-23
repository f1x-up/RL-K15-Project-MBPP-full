"""MBPP 525. Write a python function to check whether two given lines are parallel or not."""
import pytest

TASK_ID = 525
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('parallel_lines([1, 0, 2], [3, 0, 4])', True, 'boundary', 'вертикальные прямые: деление на ноль'),
    ('parallel_lines([1, 2, 0], [2, 1, 0])', False, 'incomplete', 'коэффициенты переставлены'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
