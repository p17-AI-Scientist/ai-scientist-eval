"""Sankey diagram of the exam points that each model loses, split by exam.

Each link goes from a model to an exam. The link width is the mean number of
points the model loses on that exam in one pass over all tasks (maximum points
minus mean points). The numbers are the same as in `analysis.report`.

    uv run --with plotly python -m analysis.sankey OUT.html JOB_DIR [--title TITLE]
"""

import argparse
from collections import defaultdict
from pathlib import Path

from analysis.pareto import SHORT_MODEL, model_key
from analysis.report import Tasks, exam_of, load_trials, task_stats

# Categorical palette slots 1-3 (dataviz skill), one fixed color per model.
MODEL_COLORS = {"Qwen 3.6": "#257de0", "GPT-OSS": "#f47230", "Mistral 3.2": "#00b894"}


def lost_points(job_dir: Path) -> dict[str, dict[str, float]]:
    """Mean lost points per pass: model short name -> exam -> points >= 0."""
    tasks = Tasks()
    lost: dict[str, dict[str, float]] = defaultdict(lambda: defaultdict(float))
    for (_, model), by_task in load_trials(job_dir, tasks).items():
        name = SHORT_MODEL[model_key(model)]
        for task, trials in by_task.items():
            maximum, _ = tasks.max_points(task)
            lost[name][exam_of(task)] += maximum - task_stats(task, trials, tasks).mean
    return lost


def plot(lost: dict[str, dict[str, float]], out: Path, title: str) -> None:
    import plotly.graph_objects as go

    models = [m for m in MODEL_COLORS if m in lost]
    exams = sorted({e for by_exam in lost.values() for e in by_exam})
    totals = {m: sum(lost[m].values()) for m in models}
    labels = [f"{m}: {totals[m]:.1f} lost" for m in models] + exams
    links = [(i, len(models) + j, lost[m][e], m)
             for i, m in enumerate(models) for j, e in enumerate(exams) if lost[m].get(e, 0) > 0]

    def rgba(hex_color: str, alpha: float) -> str:
        r, g, b = (int(hex_color[i:i + 2], 16) for i in (1, 3, 5))
        return f"rgba({r},{g},{b},{alpha})"

    fig = go.Figure(go.Sankey(
        valueformat=".1f",
        valuesuffix=" points",
        node=dict(label=labels, pad=18, thickness=14, line=dict(width=0),
                  color=[MODEL_COLORS[m] for m in models] + ["#b3b3b3"] * len(exams)),
        link=dict(source=[s for s, *_ in links], target=[t for _, t, *_ in links],
                  value=[v for _, _, v, _ in links],
                  color=[rgba(MODEL_COLORS[m], 0.35) for *_, m in links]),
    ))
    fig.update_layout(title=dict(text=title, font=dict(size=16, color="#191919")),
                      font=dict(size=13, color="#191919"), paper_bgcolor="white",
                      width=900, height=520, margin=dict(l=20, r=20, t=60, b=20))
    # Embedded plotly.js (about 4.6 MB): the page also opens without network access.
    fig.write_html(out, include_plotlyjs=True)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("out", type=Path, help="output page (.html)")
    parser.add_argument("job", type=Path, help="job folder")
    parser.add_argument("--title", default="Lost exam points per pass, by model and exam")
    args = parser.parse_args()
    lost = lost_points(args.job)
    for model, by_exam in lost.items():
        print(model, {e: round(v, 2) for e, v in sorted(by_exam.items())}, f"total={sum(by_exam.values()):.2f}")
    plot(lost, args.out, args.title)
    print(f"wrote {args.out}")


if __name__ == "__main__":
    main()
