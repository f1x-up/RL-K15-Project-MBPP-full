"""MBPP 906. Write a function to extract year, month and date from a url by using regex."""
import pytest

TASK_ID = 906
CASES = [
    # вызов, ожидаемый ответ, класс ошибки, зачем тест
    ('extract_date("https://example.com/1999/12/31/a/")', [('1999', '12', '31')], 'incomplete', 'год не из 2000-х'),
    ('extract_date("https://example.com/about/")', [], 'boundary', 'даты в адресе нет'),
]


@pytest.mark.parametrize("expression, expected, kind, why", CASES)
def test_extra(check, expression, expected, kind, why):
    check(expression, expected)
