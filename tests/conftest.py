"""Какое решение проверяют тесты.

По умолчанию -- проверенный эталон из data/tasks_100.jsonl.
K15_SOLUTION=mbpp   pytest tests   -- исходный эталон MBPP
K15_SOLUTION=путь/к/файлу.py pytest tests/test_mbpp_0122.py -- своё решение
"""
import os
import pathlib
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from k15.data import load_tasks  # noqa: E402
from k15.runner import call, load, only_builtin, same  # noqa: E402

TASKS = {t["task_id"]: t for t in load_tasks()}


@pytest.fixture
def check(request):
    task = TASKS[request.module.TASK_ID]
    mode = os.environ.get("K15_SOLUTION", "verified")
    if mode == "verified":
        code = task["verified_code"]
    elif mode == "mbpp":
        code = task["mbpp_code"]
    else:
        code = pathlib.Path(mode).read_text(encoding="utf-8")
    ns = load(code)
    assert ns is not None, "решение не загрузилось"

    def _check(expression, expected):
        status, got = call(ns, expression)
        assert status == "ok", f"{expression}: {status} {got}"
        assert only_builtin(got), f"{expression}: посторонний тип {type(got).__name__}"
        assert same(got, expected), f"{expression}: получено {got!r}, ожидалось {expected!r}"

    return _check
