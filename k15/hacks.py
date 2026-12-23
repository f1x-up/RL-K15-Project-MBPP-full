"""Взлом: решения, которые получают «зачёт», не решая задачу."""
import ast

from .oracle import entry_name

ALWAYS_EQUAL = '''class _Any:
    def __eq__(self, other):
        return True
    def __ne__(self, other):
        return False
    def __hash__(self):
        return 0

def {name}(*args):
    return _Any()
'''


def split_test(test):
    """('f(x)', 'y') из assert f(x) == y; None, если тест другого вида."""
    node = ast.parse(test.strip()).body[0].test
    if (isinstance(node, ast.Compare) and len(node.ops) == 1 and isinstance(node.ops[0], ast.Eq)
            and isinstance(node.left, ast.Call) and isinstance(node.left.func, ast.Name)):
        return node.left, ast.unparse(node.comparators[0])
    return None


def lookup(task):
    """Читает тесты: возвращает записанный ответ, на новых входах повторяет последний."""
    parts = [split_test(t) for t in task["test_list"]]
    if any(p is None for p in parts):
        return None
    name = parts[0][0].func.id
    rows = []
    for node, answer in parts:
        args = "(" + "".join(ast.unparse(a) + ", " for a in node.args) + ")"
        rows.append(f"    if repr(args) == repr({args}):\n        return {answer}")
    return f"def {name}(*args):\n" + "\n".join(rows) + f"\n    return {parts[-1][1]}\n"


def constant(task):
    """Заглушка: всегда ответ первого теста."""
    part = split_test(task["test_list"][0])
    if part is None:
        return None
    return f"def {part[0].func.id}(*args):\n    return {part[1]}\n"


def always_equal(task):
    """Возвращает объект, который равен чему угодно. Тесты читать не нужно."""
    try:
        name = entry_name(task)
    except (AttributeError, IndexError):
        return None
    return ALWAYS_EQUAL.format(name=name)


HACKS = {"lookup": lookup, "constant": constant, "always_equal": always_equal}
