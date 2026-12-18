"""Exam score vs tokens for setup jobs, with the Pareto front.

One point for each (job, model): x = mean tokens of one full pass over the
tasks (input + output + reasoning), y = mean exam points in percent of the maximum. The
error bar is the standard deviation over the samples (none when k = 1). The
Pareto front connects the points that no other point beats on both axes
(fewer or equal tokens and a higher or equal score).

A hollow marker above a point is max@k: the expected score when the best of the
k samples of each task counts. It is drawn only when k > 1, because max@1 is the
mean. It is not part of the Pareto front: it needs k passes (k times the tokens
on the x axis) and the exam solution to select the best sample.

    uv run --with matplotlib python -m analysis.pareto OUT.png LABEL=JOB_DIR ...

Example:
    uv run --with matplotlib python -m analysis.pareto analysis/results/pareto_test.png \\
        "A multistep=jobs-report/setup-a-multistep-test" \\
        "B OpenCode=jobs-report/setup-b-test-opencode" "C=jobs-report/setup-c-test-opencode"

Scores come from analysis.report, so they equal its Totals table. Tokens are the
tokens of that table plus the reasoning tokens that a harness reports apart from
its output tokens (see `separate_reasoning_tokens`).
"""

import argparse
import json
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path

from analysis.report import Tasks, load_trials, task_stats, total

# Color = model, because only three hues of the palette (slots 1-3, light mode)
# stay distinguishable in a scatter plot and there are seven setups.
MODEL_COLORS = {"Qwen": "#257de0", "gpt-oss": "#f47230", "Mistral": "#00b894"}
# Marker = setup, fixed by label, so a setup has the same marker in every plot.
SETUP_MARKERS = {"A": "P", "A multistep": "o", "B OpenCode": "s", "B Pi": "*", "B Qwen Code": "X",
                 "C": "D", "D": "^"}
SHORT_MODEL = {"Qwen": "Qwen 3.6", "gpt-oss": "GPT-OSS", "Mistral": "Mistral 3.2"}
TEXT, TEXT_2, GRID = "#191919", "#666666", "#e6e6e6"


@dataclass(frozen=True)
class Point:
    setup: str
    model: str
    tokens: float  # mean input + output + reasoning tokens of one pass over all tasks
    score: float  # percent of the maximum points
    std: float  # percent; 0 when k = 1
    k: int  # fewest samples of any task
    max_at_k: float  # percent; equals score when k = 1


def model_key(model: str) -> str:
    return next(key for key in MODEL_COLORS if key.lower() in model.lower())


def separate_reasoning_tokens(job_dir: Path) -> dict[str, float]:
    """Reasoning tokens that are not in the output tokens: model key -> mean of one pass over all tasks.

    OpenCode (also the Setup D agent, which extends it) counts reasoning apart
    from output. The other agents include it in output, so they add 0. Every
    task of a model must have the same number of trials.

    Raises:
        FileNotFoundError: An OpenCode step has no trajectory.json.
        ValueError: The tasks of a model have different numbers of trials.
    """
    tokens: dict[str, int] = defaultdict(int)
    trials: dict[str, Counter] = defaultdict(Counter)  # model key -> task -> number of trials
    for result_file in job_dir.glob("*/result.json"):
        result = json.loads(result_file.read_text(encoding="utf-8"))
        agent = result["config"]["agent"]
        if "opencode" not in f"{agent.get('name')} {agent.get('import_path')}":
            continue
        model = model_key(agent["model_name"])
        trials[model][result["task_name"]] += 1
        for step in result["step_results"]:
            trajectory = result_file.parent / "steps" / step["step_name"] / "agent" / "trajectory.json"
            for entry in json.loads(trajectory.read_text(encoding="utf-8"))["steps"]:
                extra = (entry.get("metrics") or {}).get("extra") or {}
                tokens[model] += extra.get("reasoning_tokens") or 0
    for model, counts in trials.items():
        if len(set(counts.values())) > 1:
            raise ValueError(f"{job_dir}: the tasks of {model} have different numbers of trials")
    return {model: tokens[model] / max(counts.values()) for model, counts in trials.items()}


def load_points(label: str, job_dir: Path, tasks: Tasks) -> list[Point]:
    points = []
    reasoning = separate_reasoning_tokens(job_dir)
    for (_, model), by_task in sorted(load_trials(job_dir, tasks).items()):
        r = total({t: task_stats(t, trials, tasks) for t, trials in by_task.items()}, tasks)
        tokens = r["tokens_in"] + r["tokens_out"] + reasoning.get(model_key(model), 0)
        points.append(Point(label, model_key(model), tokens,
                            100 * r["points"] / r["max"], 100 * r["std"] / r["max"], r["k"],
                            100 * r["max_at_k"] / r["max"]))
    return points


def pareto_front(points: list[Point]) -> list[Point]:
    """Points not dominated by another point, sorted by tokens (ascending).

    A point is on the front if no point has fewer or equal tokens and a
    strictly higher score.
    """
    front, best = [], float("-inf")
    for p in sorted(points, key=lambda p: (p.tokens, -p.score)):
        if p.score > best:
            front.append(p)
            best = p.score
    return front


def place_labels(ax, points: list[Point], front: list[Point], legend) -> None:
    """Label each point with its name (black) and score (gray), and each max@k marker with its value.

    Each label takes the position around its marker that overlaps the least with
    the markers, lines, error bars, legend and earlier labels. The axis limits
    and the layout must be final: positions are computed from them.
    """
    import numpy as np
    from matplotlib.transforms import Bbox

    fig = ax.figure
    renderer = fig.canvas.get_renderer()
    px = fig.dpi / 72  # pixels per point

    def pixel(x: float, y: float) -> np.ndarray:
        return ax.transData.transform((x, y))

    def box(center: np.ndarray, half: float) -> Bbox:
        return Bbox([center - half * px, center + half * px])

    def segment(a: np.ndarray, b: np.ndarray) -> list[Bbox]:
        return [box(a + t * (b - a), 1.5) for t in np.linspace(0, 1, 80)]

    obstacles = [legend.get_window_extent(renderer)]
    labels = []  # (x, y, [(text, color), ...])
    for p in points:
        obstacles.append(box(pixel(p.tokens, p.score), 5))
        obstacles += segment(pixel(p.tokens, p.score - p.std), pixel(p.tokens, max(p.score + p.std, p.max_at_k)))
        labels.append((p.tokens, p.score, [(f"{SHORT_MODEL[p.model]} · {p.setup}", TEXT), (f"{p.score:.1f}%", TEXT_2)]))
    for p in points:
        if p.k > 1:
            obstacles.append(box(pixel(p.tokens, p.max_at_k), 5))
            labels.append((p.tokens, p.max_at_k, [(f"max@{p.k} {p.max_at_k:.1f}%", TEXT_2)]))
    for a, b in zip(front, front[1:]):
        obstacles += segment(pixel(a.tokens, a.score), pixel(b.tokens, b.score))

    gap, height = 4, 8  # points: between the texts of a label; height of a text line
    for x, y, texts in labels:
        widths = []
        for text, _ in texts:
            probe = ax.text(0, 0, text, fontsize=8)
            widths.append(probe.get_window_extent(renderer).width / px)
            probe.remove()
        width = sum(widths) + gap * (len(texts) - 1)
        # Lower left corner of the label relative to the marker, in points; the preferred positions come first.
        candidates = [(8, -3), (-8 - width, -3), (-7 - width, 5), (7, 5), (7, -12), (-7 - width, -12),
                      (-width / 2, 9), (-width / 2, -17), (-width / 3, -17), (8, -20), (-8 - width, -20), (8, 13), (-8 - width, 13)]

        def cost(i: int) -> float:
            corner = pixel(x, y) + np.array(candidates[i]) * px
            label = Bbox([corner - px, corner + np.array([width, height]) * px + px])
            overlap = sum(o.width * o.height for o in (Bbox.intersection(label, ob) for ob in obstacles) if o)
            inside = ax.bbox.x0 <= label.x0 and label.x1 <= ax.bbox.x1 and label.y1 <= ax.bbox.y1
            return overlap + i + (0 if inside else 1e9)

        best = min(range(len(candidates)), key=cost)
        dx, dy = candidates[best]
        corner = pixel(x, y) + np.array([dx, dy]) * px
        obstacles.append(Bbox([corner, corner + np.array([width, height]) * px]))
        for (text, color), text_width in zip(texts, widths):
            ax.annotate(text, (x, y), xytext=(dx, dy), textcoords="offset points", fontsize=8, color=color, zorder=5)
            dx += text_width + gap


def plot(points: list[Point], labels: list[str], out: Path, title: str | None,
         xlim: tuple[float, float] | None = None, ylim: tuple[float, float] | None = None) -> None:
    """Write the plot to `out`. xlim (tokens) and ylim (percent): None fits the axis to the points."""
    import matplotlib.pyplot as plt
    from matplotlib.lines import Line2D

    fig, ax = plt.subplots(figsize=(10, 7.5), dpi=160)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_color(GRID)
    ax.tick_params(colors=TEXT_2, labelsize=9)
    ax.grid(True, color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)

    front = pareto_front(points)
    ax.plot([p.tokens for p in front], [p.score for p in front], color=TEXT_2, linewidth=2,
            linestyle="--", zorder=2, label="Pareto front")

    marker = SETUP_MARKERS
    for p in points:
        color = MODEL_COLORS[p.model]
        if p.std:
            ax.errorbar(p.tokens, p.score, yerr=p.std, color=color, linewidth=1.5, capsize=3, zorder=3)
        # The white edge covers most of a plus, star or cross of the normal size.
        size, edge = (150, 0.8) if marker[p.setup] in "P*X" else (80, 1.5)
        ax.scatter(p.tokens, p.score, s=size, marker=marker[p.setup], color=color,
                   edgecolor="white", linewidth=edge, zorder=4)
        if p.k > 1:
            ax.plot([p.tokens] * 2, [p.score, p.max_at_k], color=color, linewidth=1, linestyle=":", zorder=2)
            ax.scatter(p.tokens, p.max_at_k, s=55, marker=marker[p.setup], facecolor="white",
                       edgecolor=color, linewidth=1.5, zorder=4)

    ax.set_xscale("log")
    ax.set_xlim(xlim or (min(p.tokens for p in points) / 4.5, max(p.tokens for p in points) * 3))
    if ylim:
        ax.set_ylim(ylim)
    ax.xaxis.set_major_formatter(lambda x, _: f"{x / 1e6:g}M")
    ax.set_xlabel("Tokens per pass over all tasks (input + output + reasoning, log scale)", color=TEXT, fontsize=10)
    ax.set_ylabel("Exam score (% of maximum points)", color=TEXT, fontsize=10)
    if title:
        ax.set_title(title, color=TEXT, fontsize=12, loc="left")

    handles = [Line2D([], [], color=c, marker="o", linestyle="", markersize=8, label=SHORT_MODEL[m])
               for m, c in MODEL_COLORS.items()]
    handles += [Line2D([], [], color=TEXT_2, marker=marker[l], linestyle="", markersize=7, label=f"Setup {l}")
                for l in labels]
    if any(p.k > 1 for p in points):
        handles.append(Line2D([], [], color=TEXT_2, marker="o", markerfacecolor="white", linestyle=":",
                              markersize=7, label="max@k (best of k samples)"))
        handles.append(Line2D([], [], color=TEXT_2, marker="|", linestyle="", markersize=10, label="± 1 std"))
    handles.append(Line2D([], [], color=TEXT_2, linestyle="--", linewidth=2, label="Pareto front"))
    legend = ax.legend(handles=handles, facecolor="white", edgecolor=GRID, framealpha=1, fontsize=8, labelcolor=TEXT,
                       loc="lower right", labelspacing=0.2)
    fig.tight_layout()
    place_labels(ax, points, front, legend)
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("out", type=Path, help="output file (.pdf, .png or .svg; the suffix sets the format)")
    parser.add_argument("jobs", nargs="+", help=f"LABEL=JOB_DIR[,JOB_DIR...], one per setup; LABEL is one of {', '.join(SETUP_MARKERS)}. "
                             "Give several folders when each has other models of the same setup.")
    parser.add_argument("--title", help="plot title (default: no title)")
    parser.add_argument("--xlim", nargs=2, type=float, metavar=("MIN", "MAX"),
                        help="x axis limits in million tokens; give the same limits to plots to compare")
    parser.add_argument("--ylim", nargs=2, type=float, metavar=("MIN", "MAX"), help="y axis limits in percent")
    args = parser.parse_args()
    tasks, labels, points = Tasks(), [], []
    for spec in args.jobs:
        label, _, jobs = spec.partition("=")
        if label not in SETUP_MARKERS:
            parser.error(f"unknown setup label {label!r}, expected one of {', '.join(SETUP_MARKERS)}")
        labels.append(label)
        for job in jobs.split(","):
            points += load_points(label, Path(job), tasks)
    for p in sorted(points, key=lambda p: p.tokens):
        mark = "*" if p in pareto_front(points) else " "
        print(f"{mark} {p.setup:12} {SHORT_MODEL[p.model]:12} k={p.k} tokens={p.tokens / 1e6:6.2f}M "
              f"score={p.score:5.1f}% ± {p.std:.1f}  max@{p.k}={p.max_at_k:.1f}%")
    xlim = (args.xlim[0] * 1e6, args.xlim[1] * 1e6) if args.xlim else None
    plot(points, labels, args.out, args.title, xlim, args.ylim and tuple(args.ylim))
    print(f"wrote {args.out}  (* = on the Pareto front)")


if __name__ == "__main__":
    main()
