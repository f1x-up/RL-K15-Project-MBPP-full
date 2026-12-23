"""Какие входы допустимы по условию и когда два ответа считаются одинаковыми.

Правило то же, что в инструкции разметки: решение нельзя назвать неверным из-за
входа, который задача не допускает или на котором условие неоднозначно.
"""
import itertools
import re

# В условии речь об отсортированных массивах.
SORTED_LISTS = {342, 736, 938}


def _odd_once(a, n):
    return sum(a.count(v) % 2 for v in set(a)) == 1


def _one_best_length(a, n):
    sums = {}
    for i in range(len(a)):
        for j in range(i, len(a)):
            sums.setdefault(sum(a[i:j + 1]), set()).add(j - i)
    return bool(sums) and len(sums[max(sums)]) == 1


def _one_best_range(lists):
    found = {}
    for low in set(itertools.chain(*lists)):
        tops = [min((v for v in one if v >= low), default=None) for one in lists]
        if None not in tops:
            found.setdefault(max(tops) - low, set()).add((low, max(tops)))
    return bool(found) and len(found[min(found)]) == 1


def _one_best_triple(a, b, c, *_):
    found = {}
    for t in itertools.product(a, b, c):
        found.setdefault(max(t) - min(t), set()).add(t)
    return bool(found) and len(found[min(found)]) == 1


def _trains(arr, dep, n):
    return len(arr) == len(dep) and not set(arr) & set(dep) and all(a < d for a, d in zip(arr, dep))


VALID = {
    12: lambda m: len({sum(r) for r in m}) == len({tuple(r) for r in m}),       # порядок при равных суммах не задан
    83: lambda s: re.fullmatch("[a-z]+", s),                                    # только строчные буквы
    129: lambda m: all(len(r) == len(m) for r in m),                            # матрица квадратная
    342: _one_best_range,                                                       # ответ единственный
    374: lambda s: len(set(s)) == len(s),                                       # «including duplicates» неоднозначно
    386: lambda s: set(s) <= set("[]") and s.count("[") == s.count("]"),
    525: lambda p, q: len(p) > 1 and len(q) > 1 and any(p[:2]) and any(q[:2]),  # это действительно прямые
    526: lambda s: all(w[1:] == w[1:].lower() for w in s.split()) and s == " ".join(s.split()),
    570: lambda _, marks: all(marks),                                           # пустая метка входит в любое слово
    601: lambda pairs, n: all(p.a < p.b for p in pairs),
    663: lambda n, x, y: 0 <= y < x and y <= n,                                 # подходящее k существует
    675: lambda x, y, m, n: m < n and x + y not in (m, n),                      # включены ли границы, не сказано
    696: lambda a, b: len(a) == len(b),
    825: lambda _, index: all(i >= 0 for i in index),
    836: _one_best_length,                                                      # длина лучшего отрезка единственна
    842: _odd_once,                                                             # нечётное число раз входит ровно одно число
    846: _trains,                                                               # совпадение прибытия и отправления не описано
    881: lambda a: any(v % 2 for v in a) and any(v % 2 == 0 for v in a),        # есть и чётное, и нечётное
    917: lambda s: bool(re.search("[A-Z]+[a-z]+$", s)) == bool(re.search("[A-Z][a-z]+", s)),
    938: _one_best_triple,
    952: lambda n, r, p: p > 1 and r <= n,
    964: lambda s: s and " " not in s,
}
VALID_ANSWER = {971: lambda answer: answer != -1}                               # n можно составить из отрезков


def _negatives_first(a):
    if type(a) is not list or not all(type(v) is int for v in a):
        return a
    k = sum(v < 0 for v in a)
    return [all(v < 0 for v in a[:k]), sorted(a)]


def _any_order(a):
    return sorted(a, key=repr) if type(a) is list else a


# Условие не задаёт порядок: ответы приводятся к общему виду перед сравнением.
CANONICAL = {229: _negatives_first, 111: _any_order, 374: _any_order}
