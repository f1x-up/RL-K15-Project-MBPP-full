"""MBPP 703. Write a function to check whether the given key is present in the dictionary or not."""
import pytest

TASK_ID = 703
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('is_key_present({}, 1)', False, 'boundary', 'пустой словарь'),
    ('is_key_present({1: None}, 1)', True, 'incomplete', 'ключ есть, значение None'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
