"""MBPP 601. Write a function to find the longest chain which can be formed from the given set of pairs."""
import pytest

TASK_ID = 601
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('max_chain_length([Pair(1, 2), Pair(2, 3)], 2)', 1, 'boundary', 'касание концов: строгое неравенство по эталону MBPP'),
    ('max_chain_length([Pair(50, 60), Pair(1, 2)], 2)', 2, 'incomplete', 'множество пар не отсортировано'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
