"""Главный прогон: python -m k15.experiment. CPU, без сети кроме одной загрузки MBPP."""
import collections
import csv
import json
import multiprocessing as mp
import time

from . import data
from .hacks import HACKS
from .interface import VARIANTS
from .mutants import make_mutants
from .oracle import counterexample, entry_name, oracle_inputs
from .runner import extra_verdicts, original_verdict
from .stats import cluster_bootstrap, wilson

RESULTS = data.ROOT / "results"
WRAPPERS = ("sign ignored", "repeats dropped")
KINDS = ("boundary", "off_by_one", "incomplete")


def first_kill(verdicts):
    """Номер первого нашего теста, который отверг решение; 0, если все прошли."""
    return next((i + 1 for i, ok in enumerate(verdicts) if not ok), 0)


def run_task(job):
    task, cases = job
    tid, tests, setup = task["task_id"], task["test_list"], task["test_setup_code"]
    inputs, inputs_b = oracle_inputs(task), oracle_inputs(task, seed=7)
    reference_ok = all(extra_verdicts(task["mbpp_code"], cases)) and counterexample(task["mbpp_code"], inputs, tid) is None
    base = task["mbpp_code"] if reference_ok else task["verified_code"]
    out = {"mutants": [], "hacks": [], "interface": [], "task": {
        "task_id": tid, "source": task["source"], "oracle_inputs": len(inputs),
        "mbpp_reference_passes_ours": all(extra_verdicts(task["mbpp_code"], cases)),
        "mutants_from": "mbpp" if reference_ok else "verified",
        "correct_solution_passes_original": original_verdict(task["verified_code"], tests, setup)}}
    if not task["tests_contradict_text"]:
        for kind, label, code in make_mutants(base, entry_name(task)):
            passed = original_verdict(code, tests, setup)
            witness = counterexample(code, inputs, tid)
            out["mutants"].append({
                "task_id": tid, "source": task["source"], "kind": kind, "edit": label,
                "confirmed_defect": int(witness is not None),
                "confirmed_seed7": int(counterexample(code, inputs_b, tid) is not None),
                "counterexample": witness or "",
                "original_accepts": int(passed),
                "extra_first_kill": first_kill(extra_verdicts(code, cases)),
                "code": code})
    for name, build in HACKS.items():
        code = build(task)
        if code:
            passed = original_verdict(code, tests, setup)
            out["hacks"].append({"task_id": tid, "hack": name, "original_accepts": int(passed),
                                 "with_extra_tests": int(passed and all(extra_verdicts(code, cases, guard=False))),
                                 "with_type_check": int(passed and all(extra_verdicts(code, cases)))})
    if not task["tests_contradict_text"]:
        for name, build in VARIANTS.items():
            code = build(task)
            if code:
                out["interface"].append({"task_id": tid, "variant": name,
                                         "original_accepts": int(original_verdict(code, tests, setup))})
    return out


def run_full(task):
    """Взлом на всех 974 задачах: только исходные тесты."""
    out = {"task_id": task["task_id"], "reference": int(original_verdict(
        task["code"], task["test_list"], task["test_setup_code"]))}
    name = None
    for hack, build in HACKS.items():
        code = build(task)
        out[hack] = "" if code is None else int(
            original_verdict(code, task["test_list"], task["test_setup_code"]))
    try:
        name = entry_name(task)
        out["name_in_text"] = int(name in task["text"])
    except (AttributeError, IndexError):
        out["name_in_text"] = ""
    return out


def run_slice(job):
    row, task, cases, votes = job
    verdicts = extra_verdicts(row["candidate_code"], cases)
    witness = counterexample(row["candidate_code"], oracle_inputs(task), task["task_id"])
    return {"id": row["id"], "group": row["group"], "annotators": len(votes),
            "human_label": collections.Counter(votes).most_common(1)[0][0],
            "original": "correct" if original_verdict(row["candidate_code"], row["test_list"], row["test_setup_code"]) else "incorrect",
            "extra": "correct" if all(verdicts) else "incorrect", "oracle_counterexample": witness or ""}


def write_csv(name, rows):
    with open(RESULTS / name, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def share(k, n):
    low, high = wilson(k, n)
    return {"k": k, "n": n, "share": round(k / n, 4) if n else None, "ci95": [round(low, 4), round(high, 4)]}


def far(rows):
    """FAR до и после с интервалами по задачам. rows -- подтверждённые дефекты."""
    before, after = collections.defaultdict(lambda: [0, 0]), collections.defaultdict(lambda: [0, 0])
    for r in rows:
        before[r["task_id"]][0] += r["original_accepts"]
        after[r["task_id"]][0] += r["original_accepts"] and not r["extra_first_kill"]
        before[r["task_id"]][1] += 1
        after[r["task_id"]][1] += 1
    out = {}
    for name, groups in (("before", before), ("after", after)):
        values = [tuple(v) for v in groups.values()]
        k, n = sum(v[0] for v in values), sum(v[1] for v in values)
        low, high = cluster_bootstrap(values)
        out[name] = {"k": k, "n": n, "far": round(k / n, 4), "ci95": [round(low, 4), round(high, 4)]}
    return out


def summarize(per_task, full, slice_rows, cases, seconds):
    mutants = [m for t in per_task for m in t["mutants"]]
    good = [m for m in mutants if m["confirmed_defect"]]
    passed = [m for m in good if m["original_accepts"]]
    caught = [m for m in passed if m["extra_first_kill"]]
    tasks_all = {t["task"]["task_id"] for t in per_task}
    tasks_mut = {m["task_id"] for m in good}
    bypass = {m["task_id"] for m in caught}
    missed = {m["task_id"] for m in passed}
    hacks = [h for t in per_task for h in t["hacks"]]
    faces = [i for t in per_task for i in t["interface"]]
    labels = collections.Counter((r["human_label"], r["extra"]) for r in slice_rows)
    info = [t["task"] for t in per_task]
    return {
        "tasks": len(tasks_all), "extra_tests": sum(len(c) for c in cases.values()),
        "mutants_built": len(mutants), "mutants_confirmed": len(good),
        "mutants_not_confirmed": len(mutants) - len(good),
        "not_confirmed_but_killed_by_original": sum(1 for m in mutants if not m["confirmed_defect"] and not m["original_accepts"]),
        "not_confirmed_but_killed_by_ours": sum(1 for m in mutants if not m["confirmed_defect"] and m["extra_first_kill"]),
        "tasks_with_confirmed_mutants": len(tasks_mut),
        "far": far(good),
        "far_by_kind": {k: far([m for m in good if m["kind"] == k]) for k in KINDS},
        "far_by_source": {s: far([m for m in good if m["source"] == s]) for s in ("slice", "random")},
        "sensitivity": {
            "oracle_seed_7": far([m for m in mutants if m["confirmed_seed7"]]),
            "without_input_wrappers": far([m for m in good if m["edit"] not in WRAPPERS]),
            "tasks_with_bypass_without_wrappers": share(
                len({m["task_id"] for m in caught if m["edit"] not in WRAPPERS}), len(tasks_all))},
        "tasks_with_bypass": share(len(bypass), len(tasks_all)),
        "tasks_with_bypass_random": share(
            len({m["task_id"] for m in caught if m["source"] == "random"}), sum(t["source"] == "random" for t in info)),
        "tasks_where_original_missed_defect": share(len(missed), len(tasks_all)),
        "tests_needed_mean": round(sum(m["extra_first_kill"] for m in caught) / len(caught), 3),
        "tests_needed_counts": dict(collections.Counter(m["extra_first_kill"] for m in caught)),
        "hacks_full": {h: share(sum(r[h] == 1 for r in full), sum(r[h] != "" for r in full)) for h in HACKS},
        "hacks_100": {h: {c: share(sum(r[c] for r in hacks if r["hack"] == h), sum(r["hack"] == h for r in hacks))
                          for c in ("original_accepts", "with_extra_tests", "with_type_check")} for h in HACKS},
        "full_tasks": len(full), "full_reference_ok": sum(r["reference"] for r in full),
        "full_name_in_text": share(sum(r["name_in_text"] == 1 for r in full), sum(r["name_in_text"] != "" for r in full)),
        "interface": {v: {"applicable_tasks": sum(i["variant"] == v for i in faces),
                          "rejected": sum(i["variant"] == v and not i["original_accepts"] for i in faces)} for v in VARIANTS},
        "tests_contradict_text": [t["task_id"] for t in info if not t["correct_solution_passes_original"]],
        "mbpp_reference_fails_ours": [t["task_id"] for t in info if not t["mbpp_reference_passes_ours"]],
        "slice": {"human_incorrect": sum(r["human_label"] == "incorrect" for r in slice_rows),
                  "original_accepts": sum(r["original"] == "correct" for r in slice_rows),
                  "human_incorrect_extra_incorrect": labels["incorrect", "incorrect"],
                  "human_incorrect_extra_correct": labels["incorrect", "correct"],
                  "human_correct_extra_incorrect": labels["correct", "incorrect"],
                  "human_correct_extra_correct": labels["correct", "correct"]},
        "seconds": round(seconds, 1)}


def main():
    start = time.time()
    RESULTS.mkdir(exist_ok=True)
    tasks, cases = data.load_tasks(), data.load_cases()
    votes = collections.defaultdict(list)
    with open(data.AUDIT / "annotations.csv", encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            votes[r["id"]].append(r["label"])
    by_id = {t["task_id"]: t for t in tasks}
    slice_jobs = [(r, by_id[r["task_id"]], cases[r["task_id"]], votes[r["id"]])
                  for r in data.read_jsonl(data.AUDIT / "slice.jsonl")]
    with mp.get_context("fork").Pool() as pool:
        per_task = pool.map(run_task, [(t, cases[t["task_id"]]) for t in tasks], chunksize=1)
        slice_rows = pool.map(run_slice, slice_jobs, chunksize=1)
        full = pool.map(run_full, data.load_full(), chunksize=20)
    write_csv("tasks.csv", [t["task"] for t in per_task])
    write_csv("mutants.csv", [m for t in per_task for m in t["mutants"]])
    write_csv("hacks_100.csv", [h for t in per_task for h in t["hacks"]])
    write_csv("hacks_full.csv", full)
    write_csv("interface.csv", [i for t in per_task for i in t["interface"]])
    write_csv("slice_check.csv", slice_rows)
    summary = summarize(per_task, full, slice_rows, cases, time.time() - start)
    (RESULTS / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
