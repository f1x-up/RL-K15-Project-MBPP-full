"""Рисунок для отчёта: python -m k15.plot."""
import json

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from .data import ROOT

NAMES = {"all": "Все дефекты", "boundary": "Границы", "off_by_one": "Сдвиг на единицу",
         "incomplete": "Неполная обработка"}


def main():
    s = json.loads((ROOT / "results" / "summary.json").read_text(encoding="utf-8"))
    groups = {"all": s["far"], **s["far_by_kind"]}
    fig, ax = plt.subplots(figsize=(8, 4))
    for shift, when, color, label in ((-0.2, "before", "#8C8C8C", "3 исходных теста"),
                                      (0.2, "after", "#7A1FE0", "3 исходных + 2 наших")):
        xs = [i + shift for i in range(len(groups))]
        ys = [100 * g[when]["far"] for g in groups.values()]
        ax.bar(xs, ys, 0.36, color=color, label=label)
        for x, y, g in zip(xs, ys, groups.values()):
            low, high = (100 * v for v in g[when]["ci95"])
            ax.plot([x, x], [low, high], color="#333333", lw=1)
            ax.text(x, high + 1.2, f"{y:.1f}%".replace(".", ","), ha="center", fontsize=10, color="#191919")
    ax.set_xticks(range(len(groups)), [f"{NAMES[k]}\n(n = {g['before']['n']})" for k, g in groups.items()])
    ax.set_ylabel("Приняты ошибочно, %")
    ax.set_ylim(0, 72)
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(frameon=False, loc="upper right")
    fig.tight_layout()
    fig.savefig(ROOT / "results" / "far.png", dpi=150)


if __name__ == "__main__":
    main()
