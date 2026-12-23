"""MBPP 846. Write a function to find the minimum number of platforms required for a railway/bus station."""
import pytest

TASK_ID = 846
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('find_platform([900, 905], [910, 920], 2)', 2, 'incomplete', 'поезда пересекаются'),
    ('find_platform([900, 1000], [930, 1100], 2)', 1, 'incomplete', 'поезда не пересекаются'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
