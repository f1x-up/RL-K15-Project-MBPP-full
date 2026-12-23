"""Независимое подтверждение дефекта.

Если назвать ошибочным всё, что не прошло наши тесты, то FAR после усиления
равен нулю по определению. Поэтому дефект подтверждается отдельно: решение и
проверенный эталон сравниваются на входах числом до 300. Это вызовы исходных
тестов MBPP и их небольшие случайные изменения, допустимые по условию
(domain.py). Наши тесты здесь не используются.
"""
import ast
import copy
import random

from .domain import CANONICAL, SORTED_LISTS, VALID, VALID_ANSWER
from .runner import call, load, only_builtin, same

N_INPUTS = 300
REFERENCE_LIMIT = 0.1  # вход, на котором эталон думает дольше, пропускается
MAX_SLOW = 10
# В условии речь о списке чисел или о числах вообще: внутри коллекций допустимы отрицательные.
NEGATIVE_ITEMS = {616, 525, 881, 229, 863, 796, 503, 629, 12, 322, 258, 357, 366, 4, 120, 426, 530,
                  817, 836, 919, 889, 342, 431, 106, 328, 587, 561, 736, 114, 696, 825, 811, 842}
NEGATIVE_TOP = {404, 835, 887}
ZERO_TOP = {637, 770, 837, 654, 224, 383, 543, 14, 452, 675, 663, 404, 835, 887, 246}
# Пустая коллекция или строка -- осмысленный вход.
EMPTY = {106, 570, 431, 587, 561, 749, 796, 503, 792, 629, 114, 12, 696, 258, 825, 764, 461,
         105, 238, 426, 451, 474, 621, 667, 703, 736, 811, 817, 889, 919, 913, 787, 794, 917}
CHARS = "abzAZ019 _#"


def parse_call(test):
    """Выражение вызова из строки вида assert f(x) == y."""
    node = ast.parse(test.strip()).body[0].test
    while not isinstance(node, ast.Call):
        node = node.left
    return node


def entry_name(task):
    return parse_call(task["test_list"][0]).func.id


def _int(rng, value, low, high):
    span = max(3, abs(value) // 3)
    options = [value + rng.choice((-2, -1, 1, 2)), rng.randint(value - span, value + span),
               rng.randint(low, max(low, min(high, 50))), low]
    return min(max(rng.choice(options), low), high)


def _string(rng, value, allow_empty):
    chars = list(value)
    for _ in range(rng.randint(1, 3)):
        kind = rng.randrange(5)
        i = rng.randrange(len(chars) + 1)
        if kind == 0 and chars:
            chars.pop(min(i, len(chars) - 1))
        elif kind == 1:
            chars.insert(i, rng.choice(CHARS))
        elif kind == 2 and chars:
            j = min(i, len(chars) - 1)
            chars[j] = chars[j].swapcase()
        elif kind == 3 and chars:
            chars.insert(i, rng.choice(chars))
        elif chars:
            chars = chars[:max(1, i)]
    if not chars and allow_empty:
        return ""
    return "".join(chars) or value


class _Mutator(ast.NodeTransformer):
    def __init__(self, rng, task_id, low, high):
        self.rng, self.high = rng, high
        self.rate = rng.choice((0.15, 0.4, 0.8))
        self.depth = 0
        self.low_top = -high if task_id in NEGATIVE_TOP else min(low, 0 if task_id in ZERO_TOP else 1)
        self.low_item = -high if task_id in NEGATIVE_ITEMS else min(low, 1)
        self.empty = task_id in EMPTY

    def visit_UnaryOp(self, node):
        if isinstance(node.op, ast.USub) and isinstance(node.operand, ast.Constant):
            return self.visit_Constant(ast.Constant(-node.operand.value))
        return self.generic_visit(node)

    def visit_Constant(self, node):
        value = node.value
        if self.rng.random() > self.rate or isinstance(value, float) or value is None:
            return node
        if isinstance(value, bool):
            return ast.Constant(not value)
        if isinstance(value, int):
            low = self.low_item if self.depth else self.low_top
            return ast.Constant(_int(self.rng, value, low, self.high))
        return ast.Constant(_string(self.rng, value, self.empty))

    def _collection(self, node):
        before = ast.unparse(node)
        self.depth += 1
        self.generic_visit(node)
        self.depth -= 1
        if isinstance(node, ast.List) and self.rng.random() < 0.5:
            items = node.elts
            kind = self.rng.randrange(5)
            if kind == 0 and items:
                items.pop(self.rng.randrange(len(items)))
            elif kind == 1 and items:
                items.insert(self.rng.randrange(len(items) + 1), copy.deepcopy(self.rng.choice(items)))
            elif kind == 2:
                self.rng.shuffle(items)
            elif kind == 3 and items:
                del items[self.rng.randint(1, len(items)):]
            elif self.empty and self.rng.random() < 0.3:
                items.clear()
            if not items and not self.empty:
                return ast.parse(before, mode="eval").body
        return node

    def visit_List(self, node):
        return self._collection(node)

    def visit_Tuple(self, node):
        return self._collection(node)

    def visit_Dict(self, node):
        self.depth += 1
        node.values = [self.visit(v) for v in node.values]
        self.depth -= 1
        if len(node.keys) > (0 if self.empty else 1) and self.rng.random() < 0.3:
            i = self.rng.randrange(len(node.keys))
            node.keys.pop(i), node.values.pop(i)
        return node


def _ints(nodes):
    return [n.value for call_ in nodes for n in ast.walk(call_)
            if isinstance(n, ast.Constant) and type(n.value) is int]


def _length_links(calls):
    """Пары (i, j): аргумент i во всех исходных тестах равен длине списка j."""
    links = {}
    for i in range(len(calls[0].args)):
        for j in range(len(calls[0].args)):
            if all(len(c.args) > max(i, j) and isinstance(c.args[i], ast.Constant)
                   and isinstance(c.args[j], ast.List) and c.args[i].value == len(c.args[j].elts)
                   for c in calls):
                links.setdefault(i, j)
    return links


def _sort_lists(node):
    for x in ast.walk(node):
        if isinstance(x, ast.List) and all(not isinstance(e, ast.List) for e in x.elts):
            x.elts.sort(key=lambda e: ast.literal_eval(e))


def _valid(task_id, node, ns):
    if task_id not in VALID:
        return True
    args = [eval(ast.unparse(a), ns) for a in node.args]
    return bool(VALID[task_id](*args))


def oracle_inputs(task, seed=2026, n=N_INPUTS):
    """[(вызов, верный ответ)]: исходные вызовы и случайные допустимые входы."""
    tid = task["task_id"]
    calls = [parse_call(t) for t in task["test_list"]]
    links = _length_links(calls)
    ints = _ints(calls)
    negatives = any(isinstance(x, ast.UnaryOp) and isinstance(x.op, ast.USub)
                    for c in calls for x in ast.walk(c))
    low = -max(ints) if negatives else min(ints, default=1)
    high = max(ints, default=1) * 13 // 10 + 3
    rng = random.Random(seed * 1000 + tid)
    ns = load(task["verified_code"])
    out, seen, slow = [], set(), 0
    for step in range(n * 10):
        if len(out) >= n or slow >= MAX_SLOW:
            break
        if step < len(calls):
            node = copy.deepcopy(calls[step])
        else:
            node = _Mutator(rng, tid, low, high).visit(copy.deepcopy(rng.choice(calls)))
            if tid in SORTED_LISTS:
                _sort_lists(node)
            for i, j in links.items():
                node.args[i] = ast.Constant(len(node.args[j].elts))
        expression = ast.unparse(ast.fix_missing_locations(node))
        if expression in seen or not _valid(tid, node, ns):
            continue
        seen.add(expression)
        status, answer = call(ns, expression, REFERENCE_LIMIT)
        slow += status == "timeout"
        if status == "ok" and VALID_ANSWER.get(tid, lambda _: True)(answer):
            out.append((expression, answer))
    return out


def counterexample(code, inputs, task_id=None):
    """Первый допустимый вход, на котором решение расходится с эталоном, или None."""
    canonical = CANONICAL.get(task_id, lambda x: x)
    ns = load(code)
    if ns is None:
        return "не загружается"
    for expression, answer in inputs:
        status, got = call(ns, expression)
        if status != "ok" or not only_builtin(got) or not same(canonical(got), canonical(answer)):
            return expression
    return None
