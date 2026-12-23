"""Данные: полный MBPP и наш срез из 100 задач с тестами."""
import importlib.util
import json
import pathlib
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[1]
TASKS = ROOT / "data" / "tasks_100.jsonl"
CACHE = ROOT / "data" / "cache" / "mbpp.jsonl"
URL = "https://raw.githubusercontent.com/google-research/google-research/master/mbpp/mbpp.jsonl"
AUDIT = ROOT / "отчётные документы" / "audit"


def read_jsonl(path):
    text = pathlib.Path(path).read_text(encoding="utf-8")
    return [json.loads(line) for line in text.splitlines() if line.strip()]


def load_tasks():
    return read_jsonl(TASKS)


def load_full():
    """Все 974 задачи. Файл авторов MBPP, те же данные, что в конфиге full на Hugging Face."""
    if not CACHE.exists():
        CACHE.parent.mkdir(parents=True, exist_ok=True)
        urllib.request.urlretrieve(URL, CACHE)
    return read_jsonl(CACHE)


def load_cases():
    """{task_id: CASES} из файлов tests/test_mbpp_XXXX.py."""
    out = {}
    for path in sorted((ROOT / "tests").glob("test_mbpp_*.py")):
        spec = importlib.util.spec_from_file_location(path.stem, path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        out[module.TASK_ID] = module.CASES
    return out
