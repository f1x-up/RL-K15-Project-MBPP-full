"""MBPP 122. Write a function to find n’th smart number."""
import pytest

TASK_ID = 122
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('smartNumber(2)', 42, 'off_by_one', 'второй элемент ряда: 30, 42, 60'),
    ('smartNumber(1200)', 3094, 'boundary', 'ответ больше 3000: ловит зашитый предел поиска'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
