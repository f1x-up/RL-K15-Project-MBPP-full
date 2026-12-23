"""Доли с доверительными интервалами."""
import math
import random


def wilson(k, n, z=1.959964):
    if n == 0:
        return (float("nan"), float("nan"))
    p = k / n
    d = 1 + z * z / n
    mid = (p + z * z / (2 * n)) / d
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (max(0.0, mid - half), min(1.0, mid + half))


def cluster_bootstrap(groups, n_boot=4000, seed=2026):
    """95% интервал для суммы k / сумма n при повторной выборке задач, а не решений.

    groups: [(k, n)] по задачам. Дефектные решения одной задачи похожи друг на
    друга, поэтому обычный интервал по решениям был бы слишком узким.
    """
    rng = random.Random(seed)
    values = []
    for _ in range(n_boot):
        sample = rng.choices(groups, k=len(groups))
        total = sum(n for _, n in sample)
        if total:
            values.append(sum(k for k, _ in sample) / total)
    values.sort()
    return values[int(0.025 * len(values))], values[int(0.975 * len(values)) - 1]
