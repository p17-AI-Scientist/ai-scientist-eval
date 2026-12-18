"""Chart of the report: exam score against tokens, one panel for each split.

    uv run --with matplotlib python -m report.plot

It writes report/pictures/score_tokens.pdf, sized for the full text width of
the ACM two-column layout (7 in), so the text is readable without scaling.
"""

from collections import defaultdict
from pathlib import Path
from statistics import variance

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

from report.stats import MODELS, SPLITS, load, percent, task_scores  # noqa: E402

OUT = Path("report/pictures/score_tokens.pdf")
COLORS = {"Qwen": "#257de0", "GPT-OSS": "#f47230", "Mistral": "#00b894"}
MARKERS = {"A": "P", "AM": "o", "B": "s", "C": "D", "D": "^"}
NAMES = {"A": "A", "AM": "A-multistep", "B": "B", "C": "C", "D": "D"}
TEXT, TEXT_2, GRID = "#191919", "#666666", "#e6e6e6"
TITLES = {"test": "Test (66 tasks)", "dev-hard": "Dev-hard (18 tasks)"}
# Offsets in points, only for the labels that would cover another mark.
OFFSETS = {
    ("test", "Qwen", "A"): (-3, 6), ("test", "Qwen", "AM"): (0, 6), ("test", "Qwen", "C"): (4, -10),
    ("test", "GPT-OSS", "A"): (-11, 3), ("test", "GPT-OSS", "AM"): (-6, -13), ("test", "GPT-OSS", "D"): (-11, -9),
    ("test", "GPT-OSS", "C"): (6, -5), ("test", "Mistral", "A"): (-4, 6), ("test", "Mistral", "AM"): (5, -8),
    ("dev-hard", "Qwen", "A"): (-11, 3), ("dev-hard", "Qwen", "AM"): (0, 6),
    ("dev-hard", "GPT-OSS", "A"): (-11, 3), ("dev-hard", "Mistral", "A"): (-4, 6),
    ("dev-hard", "GPT-OSS", "AM"): (-14, -13),
    ("dev-hard", "GPT-OSS", "C"): (5, -9), ("dev-hard", "GPT-OSS", "D"): (4, 5),
    ("dev-hard", "Mistral", "C"): (5, -9),
}


def run_std(rows) -> float:
    """Standard deviation of one run, in percent; 0 if each task ran once."""
    trials = defaultdict(lambda: defaultdict(float))
    for r in rows:
        trials[r["task"]][r["trial"]] += r["points"]
    if any(len(t) < 2 for t in trials.values()):
        return 0.0
    total = sum(m for _, m in task_scores(rows).values())
    return 100 * sum(variance(t.values()) for t in trials.values()) ** 0.5 / total


def pareto_front(points: list[tuple[float, float]]) -> list[tuple[float, float]]:
    """The (tokens, score) points that no other point beats, sorted by tokens.

    A point beats another one if it has fewer or equal tokens and a higher or
    equal score. The score increases strictly along the returned list.
    """
    front: list[tuple[float, float]] = []
    for x, y in sorted(points, key=lambda p: (p[0], -p[1])):
        if not front or y > front[-1][1]:
            front.append((x, y))
    return front


def main() -> None:
    plt.rcParams.update({"font.size": 9, "font.family": "sans-serif", "pdf.fonttype": 42})
    fig, axes = plt.subplots(1, 2, figsize=(7, 2.9), sharey=True, sharex=True, layout="constrained")
    for ax, (split, setups) in zip(axes, SPLITS.items()):
        records, points = load(split), []
        for model in MODELS.values():
            for setup in setups:
                rows = [r for r in records if r["model"] == model and r["setup"] == setup]
                runs = len({r["trial"] for r in rows}) / len({r["task"] for r in rows})
                x = sum(r["tokens"] + r["reasoning"] for r in rows) / runs / 1e6
                y = percent(task_scores(rows))
                points.append((x, y))
                if std := run_std(rows):
                    ax.errorbar(x, y, yerr=std, color=COLORS[model], linewidth=1.2, capsize=2.5, zorder=3)
                ax.plot(x, y, MARKERS[setup], color=COLORS[model], markersize=6.5,
                        markeredgecolor="white", markeredgewidth=0.7, zorder=4)
                label = NAMES[setup]
                ax.annotate(label, (x, y), xytext=OFFSETS.get((split, model, setup), (5, 3)),
                            textcoords="offset points", fontsize=8, color=TEXT, zorder=5)
        front = pareto_front(points)
        print(split, "Pareto front:", [(round(x, 2), round(y, 1)) for x, y in front])
        ax.plot(*zip(*front), color=TEXT_2, linestyle="--", linewidth=1.1, zorder=2)
        ax.set_xscale("log")
        ax.set_xlim(0.045, 45)
        ax.set_ylim(48, 101)
        ax.set_xticks([0.1, 1, 10], ["0.1M", "1M", "10M"])
        ax.set_title(TITLES[split], fontsize=9, loc="left", color=TEXT)
        ax.set_xlabel("Tokens for one run over all tasks (log scale)", color=TEXT)
        ax.grid(color=GRID, linewidth=0.6)
        ax.set_axisbelow(True)
        ax.tick_params(colors=TEXT_2, length=2)
        ax.tick_params(which="minor", length=0)
        for side in ("top", "right", "left", "bottom"):
            ax.spines[side].set_visible(False)
    axes[0].set_ylabel("Score (% of maximum points)", color=TEXT)
    handles = [plt.Line2D([], [], color=c, marker="o", linestyle="", markersize=6, label=m) for m, c in COLORS.items()]
    handles += [plt.Line2D([], [], color=TEXT_2, marker=m, linestyle="", markersize=5.5, label=NAMES[s]) for s, m in MARKERS.items()]
    handles.append(plt.Line2D([], [], color=TEXT_2, linestyle="--", linewidth=1.1, label="Pareto front"))
    fig.legend(handles=handles, loc="outside upper center", ncol=9, frameon=False, fontsize=8.5, labelcolor=TEXT,
               handletextpad=0.3, columnspacing=1.0)
    fig.savefig(OUT)
    plt.close(fig)


if __name__ == "__main__":
    main()
