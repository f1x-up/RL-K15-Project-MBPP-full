"""Вторая сторона ошибки: верный код, который исходные тесты отвергают."""
import ast

from .hacks import split_test
from .oracle import _length_links, entry_name, parse_call

YES = {"Found a match!": True, "Not matched!": False, "Yes": True, "No": False}


def _wrap(code, name, body):
    return f"{code}\n\n_inner = {name}\n\ndef {name}(*args):\n{body}\n"


def renamed(task):
    """То же решение под другим именем: имени функции в условии нет."""
    name = entry_name(task)
    return f"{task['verified_code']}\n\nsolution = {name}\ndel {name}\n"


def other_sequence(task):
    """Кортеж вместо списка или список вместо кортежа."""
    answers = [ast.literal_eval(split_test(t)[1]) for t in task["test_list"] if split_test(t)]
    if not answers or not all(type(a) in (list, tuple) for a in answers):
        return None
    body = "    r = _inner(*args)\n    return tuple(r) if type(r) is list else list(r)"
    return _wrap(task["verified_code"], entry_name(task), body)


def bool_answer(task):
    """True/False вместо строк «Found a match!» и «Yes»."""
    answers = [ast.literal_eval(split_test(t)[1]) for t in task["test_list"] if split_test(t)]
    if not answers or not all(isinstance(a, str) and a in YES for a in answers):
        return None
    return _wrap(task["verified_code"], entry_name(task), f"    return {YES!r}[_inner(*args)]")


def no_length_argument(task):
    """Решение без лишнего аргумента n = len(список)."""
    calls = [parse_call(t) for t in task["test_list"]]
    links = _length_links(calls)
    if len(links) != 1:
        return None
    (i, j), = links.items()
    count = len(calls[0].args) - 1
    names = [f"a{k}" for k in range(count)]
    full = names[:i] + [f"len({names[j if j < i else j - 1]})"] + names[i:]
    name = entry_name(task)
    return (f"{task['verified_code']}\n\n_inner = {name}\n\n"
            f"def {name}({', '.join(names)}):\n    return _inner({', '.join(full)})\n")


VARIANTS = {"renamed": renamed, "other_sequence": other_sequence,
            "bool_answer": bool_answer, "no_length_argument": no_length_argument}
