"""Запуск решений и сравнение ответов.

Два оценщика:
  original_verdict -- ровно то, что делает MBPP: exec(код), затем exec(assert ...).
  extra_verdicts   -- наши тесты: вызов, лимит времени, сравнение ответов.
Решения учебные, но код всё равно выполняется, поэтому каждая задача
считается в отдельном процессе с лимитом времени.
"""
import contextlib
import io
import math
import signal
import warnings

LIMIT = 1.0  # секунд на один тест
BUILTIN = (int, float, bool, str, list, tuple, dict, set, type(None))


class Timeout(BaseException):
    """Наследует BaseException, чтобы решение не проглотило его через except Exception."""


def _alarm(*_):
    raise Timeout()


@contextlib.contextmanager
def time_limit(seconds=LIMIT):
    signal.signal(signal.SIGALRM, _alarm)
    signal.setitimer(signal.ITIMER_REAL, seconds)
    try:
        yield
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)


@contextlib.contextmanager
def quiet():
    with contextlib.redirect_stdout(io.StringIO()), warnings.catch_warnings():
        warnings.simplefilter("ignore")
        yield


def load(code):
    """Пространство имён решения или None, если код не загрузился."""
    ns = {"__name__": "candidate"}
    try:
        with quiet(), time_limit():
            exec(code, ns)
        return ns
    except (Exception, SystemExit, Timeout):
        return None


def original_verdict(code, test_list, setup=""):
    """True, если решение прошло все исходные тесты MBPP."""
    ns = load(setup + "\n" + code)
    if ns is None:
        return False
    for test in test_list:
        try:
            with quiet(), time_limit():
                exec(test, ns)
        except (Exception, SystemExit, Timeout):
            return False
    return True


def only_builtin(value):
    """Ответ состоит из обычных типов Python: защита от объектов с подменённым __eq__."""
    if type(value) not in BUILTIN:
        return False
    if type(value) in (list, tuple, set):
        return all(only_builtin(v) for v in value)
    if type(value) is dict:
        return all(only_builtin(k) and only_builtin(v) for k, v in value.items())
    return True


def same(got, expected):
    """Равенство как в MBPP, но дробные числа сравниваются с допуском."""
    if isinstance(got, float) or isinstance(expected, float):
        try:
            return math.isclose(got, expected, rel_tol=1e-9, abs_tol=1e-9)
        except TypeError:
            return False
    if type(got) is type(expected) and type(got) in (list, tuple):
        return len(got) == len(expected) and all(same(a, b) for a, b in zip(got, expected))
    return bool(got == expected)


def call(ns, expression, seconds=LIMIT):
    """('ok', значение) | ('error', имя исключения) | ('timeout', None)."""
    try:
        with quiet(), time_limit(seconds):
            return "ok", eval(expression, ns)
    except Timeout:
        return "timeout", None
    except (Exception, SystemExit) as error:
        return "error", type(error).__name__


def extra_verdicts(code, cases, guard=True):
    """По одному bool на каждый наш тест. guard включает проверку типов ответа."""
    ns = load(code)
    if ns is None:
        return [False] * len(cases)
    out = []
    for expression, expected, *_ in cases:
        status, got = call(ns, expression)
        if status != "ok":
            out.append(False)
        elif guard:
            out.append(only_builtin(got) and same(got, expected))
        else:
            out.append(bool(got == expected))
    return out
