"""Решения с контролируемой ошибкой по таксономии карточки проекта.

boundary    -- строгое сравнение вместо нестрогого и наоборот
off_by_one  -- константа, конец range или граница среза сдвинуты на 1
incomplete  -- потеряна ветка if, часть условия, последний элемент цикла,
               знак числа или повторяющиеся элементы
Класс hardcode (работа только на типовых случаях) строится отдельно в hacks.py:
такие решения проходят исходные тесты по построению и в основной FAR не входят.
"""
import ast
import copy

FLIP = {ast.Lt: ast.LtE, ast.LtE: ast.Lt, ast.Gt: ast.GtE, ast.GtE: ast.Gt}


def _plus(node, delta):
    op = ast.Add() if delta > 0 else ast.Sub()
    return ast.BinOp(node, op, ast.Constant(1))


def _skip_last(node):
    as_list = ast.Call(ast.Name("list", ast.Load()), [node.iter], [])
    node.iter = ast.Subscript(as_list, ast.Slice(None, ast.UnaryOp(ast.USub(), ast.Constant(1))), ast.Load())


def _is_int(node):
    return isinstance(node, ast.Constant) and type(node.value) is int


def _edits(node):
    """Все правки одного узла: (класс, описание, функция правки копии узла)."""
    if isinstance(node, ast.Compare):
        for i, op in enumerate(node.ops):
            if type(op) in FLIP:
                new = FLIP[type(op)]
                yield "boundary", f"{type(op).__name__}->{new.__name__}", (
                    lambda n, i=i, new=new: n.ops.__setitem__(i, new()))
    if _is_int(node):
        for d in (1, -1):
            yield "off_by_one", f"{node.value}->{node.value + d}", (
                lambda n, d=d: setattr(n, "value", n.value + d))
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "range":
        i = 0 if len(node.args) == 1 else 1
        if not _is_int(node.args[i]):
            for d in (1, -1):
                yield "off_by_one", f"range end {d:+d}", (
                    lambda n, i=i, d=d: n.args.__setitem__(i, _plus(n.args[i], d)))
    if isinstance(node, ast.Slice):
        for side in ("lower", "upper"):
            bound = getattr(node, side)
            if bound is not None and not _is_int(bound):
                for d in (1, -1):
                    yield "off_by_one", f"slice {side} {d:+d}", (
                        lambda n, side=side, d=d: setattr(n, side, _plus(getattr(n, side), d)))
    if isinstance(node, ast.If):
        for value in (True, False):
            yield "incomplete", f"if -> {value}", (
                lambda n, value=value: setattr(n, "test", ast.Constant(value)))
    if isinstance(node, ast.BoolOp):
        for i in range(len(node.values)):
            yield "incomplete", f"drop condition {i + 1}", (lambda n, i=i: n.values.pop(i))
    if isinstance(node, (ast.For, ast.comprehension)):
        yield "incomplete", "skip last item", _skip_last


def _entry(code, entry, helper, label):
    """Обёртка, которая портит вход перед вызовом исходного решения."""
    return (f"{code}\n\n{helper}\n\n_inner_{entry} = {entry}\n\n"
            f"def {entry}(*args):\n    # {label}\n"
            f"    return _inner_{entry}(*[_prepare(a) for a in args])\n")


DROP_SIGN = '''def _prepare(x):
    if type(x) in (int, float):
        return abs(x)
    if type(x) in (list, tuple):
        return type(x)(_prepare(v) for v in x)
    if type(x) is dict:
        return {k: _prepare(v) for k, v in x.items()}
    return x'''

DROP_REPEATS = '''def _prepare(x):
    if type(x) is list:
        out = []
        for v in x:
            if v not in out:
                out.append(v)
        return out
    return x'''


def make_mutants(code, entry):
    """[(класс, описание, код)], без повторов текста."""
    tree = ast.parse(code)
    out, seen = [], {ast.unparse(tree)}
    for index, node in enumerate(ast.walk(tree)):
        for kind, label, edit in _edits(node):
            clone = copy.deepcopy(tree)
            target = list(ast.walk(clone))[index]
            edit(target)
            text = ast.unparse(ast.fix_missing_locations(clone))
            if text not in seen:
                seen.add(text)
                line = getattr(node, "lineno", None)
                out.append((kind, label + (f" (строка {line})" if line else ""), text))
    out.append(("incomplete", "sign ignored", _entry(code, entry, DROP_SIGN, "знак числа потерян")))
    out.append(("incomplete", "repeats dropped", _entry(code, entry, DROP_REPEATS, "повторы удалены")))
    return out
