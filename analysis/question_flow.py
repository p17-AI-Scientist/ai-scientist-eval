"""Sankey diagram, one per model: how each exam question changes outcome category from setup to setup.

A question is one step of a task. Each node is (setup, category). A link from
setup X to setup Y has the number of questions that have the first category
in X and the second category in Y. Every setup job must contain the same tasks.

Categories (first match wins):
- "Agent error": the agent step raised an exception (crash, timeout, output limit).
- "Not graded": the step has no verifier result.
- "No answer written": the agent wrote no file to /app/answers/ in this step. Some
  jobs keep only result.json; there, an answer length > 0 in the agent metadata
  counts as a written answer.
- "Wrong, image not seen": the step lost points, the question shows an image, the
  model has no image input (TEXT_ONLY_MODELS), and the agent gave it no text
  description of the image. This is a modality failure.
- "Wrong, image question": the step lost points and the question shows an image
  that the model got as an image or as a text description. The cause can be the
  image or the reasoning; the results cannot separate the two.
- "Wrong, text question": an answer file exists and got less than full points.
  This is the category for failures of the model's reasoning.
- "Correct": full points.
- "Not run yet": the job has no trial of this sample of the task (the job is
  still running).

The other categories come from `optimization.harbor_io.results.step_failure`.
A job can be several folders, when each folder has other models of the same setup.
The samples of a task are numbered 1, 2, ... in the order they started. A job
spec "LABEL=JOB_DIR" uses sample 1; "LABEL=JOB_DIR@N" uses sample N, so one job
can give several columns (the flow from sample to sample).

    uv run --with plotly python -m analysis.question_flow OUT.html "LABEL=JOB_DIR[,JOB_DIR...][@N]" ... [--dataset DIR]
"""

import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path

from analysis.pareto import SHORT_MODEL, model_key
from optimization.harbor_io.results import read_trial

TEXT_ONLY_MODELS = {"GPT-OSS"}
CATEGORIES = {  # category -> color; the order is the node order in each column
    "Correct": "#257de0",
    "Wrong, text question": "#f47230",
    "Wrong, image question": "#d58fd8",
    "Wrong, image not seen": "#7d3c98",
    "No answer written": "#d4a000",
    "Agent error": "#c0392b",
    "Not graded": "#999999",
    "Not run yet": "#d9d9d9",
}
FAILURE_NAMES = {
    None: "Correct",
    "lost_points": "Wrong, text question",
    "no_answer_file": "No answer written",
    "agent_error": "Agent error",
    "not_graded": "Not graded",
}
DEFAULT_DATASET = Path.home() / "PycharmProjects/ai-scientist-dataset/tasks"

# (model, task, step) -> category
Outcomes = dict[tuple[str, str, str], str]


def image_steps(dataset: Path) -> set[tuple[str, str]]:
    """(task, step) pairs whose instruction shows an image (/app/images/...).

    Task names use "-" in place of "_", the same as in trial results.
    """
    found = set()
    for instruction in dataset.glob("*/*/steps/*/instruction.md"):
        if "/app/images/" in instruction.read_text(encoding="utf-8"):
            task = instruction.parents[2].name.replace("_", "-")
            found.add((task, instruction.parent.name))
    return found


def has_image_description(trial_dir: Path, step: str) -> bool:
    """True if the agent gave the model a text description of at least one image of this step."""
    record = trial_dir / "steps" / step / "agent" / "image_tool.json"
    return record.is_file() and json.loads(record.read_text(encoding="utf-8"))["described"] > 0


def steps_with_answer_text(trial_dir: Path) -> set[str]:
    """Names of the steps whose agent metadata in result.json records an answer of at least 1 character.

    Only the Setup A agents record the length; for other agents the set is empty.
    """
    result = json.loads((trial_dir / "result.json").read_text(encoding="utf-8"))
    return {step["step_name"] for step in result.get("step_results") or []
            if (((step.get("agent_result") or {}).get("metadata") or {}).get("answer_chars") or 0) > 0}


def load_outcomes(job_dirs: list[Path], images: set[tuple[str, str]], sample: int = 1) -> Outcomes:
    """Categories of the questions of sample `sample` (>= 1). Tasks with fewer samples are absent."""
    trials: dict[tuple[str, str], list[tuple[str, Path]]] = defaultdict(list)  # (model, task) -> (started_at, dir)
    for result_file in (f for job_dir in job_dirs for f in job_dir.glob("*/result.json")):
        result = json.loads(result_file.read_text(encoding="utf-8"))
        model = SHORT_MODEL[model_key(result["config"]["agent"].get("model_name") or "")]
        key = (model, result["task_name"].rsplit("/", 1)[-1].replace("_", "-"))
        trials[key].append((result.get("started_at") or "", result_file.parent))
    outcomes: Outcomes = {}
    for (model, _), started in trials.items():
        if len(started) < sample:
            continue
        trial_dir = sorted(started)[sample - 1][1]
        _, info = read_trial(trial_dir, with_messages=False, max_chars=0)
        task = info["task"].replace("_", "-")
        answered = steps_with_answer_text(trial_dir)
        for step in info["steps"]:
            category = FAILURE_NAMES[step["failure"]]
            if category == "No answer written" and step["step"] in answered:
                category = "Wrong, text question"
            if category == "Wrong, text question" and (task, step["step"]) in images:
                seen = model not in TEXT_ONLY_MODELS or has_image_description(trial_dir, step["step"])
                category = "Wrong, image question" if seen else "Wrong, image not seen"
            outcomes[(model, task, step["step"])] = category
    return outcomes


def plot(labels: list[str], jobs: list[Outcomes], out: Path, title: str) -> None:
    import plotly.graph_objects as go
    from plotly.subplots import make_subplots

    def rgba(hex_color: str, alpha: float) -> str:
        r, g, b = (int(hex_color[i:i + 2], 16) for i in (1, 3, 5))
        return f"rgba({r},{g},{b},{alpha})"

    models = [m for m in SHORT_MODEL.values() if any(k[0] == m for k in jobs[0])]
    fig = make_subplots(rows=len(models), cols=1, specs=[[{"type": "sankey"}]] * len(models),
                        vertical_spacing=0.07)
    cats = list(CATEGORIES)
    for row, model in enumerate(models, start=1):
        questions = sorted(k for k in jobs[0] if k[0] == model)
        counts = [Counter(job.get(q, "Not run yet") for q in questions) for job in jobs]
        node_id = {}
        node_label, node_color, node_x, node_y = [], [], [], []
        for col, count in enumerate(counts):
            present = [c for c in cats if count[c]]
            gap = 0.04
            scale = 1 - gap * (len(present) - 1)
            y = 0.0
            for c in present:
                node_id[(col, c)] = len(node_label)
                node_label.append(f"{c} {count[c]}")
                node_color.append(CATEGORIES[c])
                node_x.append(0.001 + col * 0.998 / (len(jobs) - 1))
                share = scale * count[c] / len(questions)
                node_y.append(min(0.999, max(0.001, y + share / 2)))
                y += share + gap
        source, target, value, color = [], [], [], []
        for col in range(len(jobs) - 1):
            flows = Counter((jobs[col].get(q, "Not run yet"), jobs[col + 1].get(q, "Not run yet"))
                            for q in questions)
            for (a, b), n in sorted(flows.items(), key=lambda f: (cats.index(f[0][0]), cats.index(f[0][1]))):
                source.append(node_id[(col, a)])
                target.append(node_id[(col + 1, b)])
                value.append(n)
                color.append(rgba(CATEGORIES[a], 0.35))
        fig.add_trace(go.Sankey(
            arrangement="snap", valuesuffix=" questions",
            node=dict(label=node_label, color=node_color, pad=10, thickness=14, line=dict(width=0)),
            link=dict(source=source, target=target, value=value, color=color),
        ), row=row, col=1)
        top = fig.data[-1].domain.y[1]
        fig.add_annotation(text=f"<b>{model}</b> ({len(questions)} questions)", x=0, y=top, yshift=46,
                           xref="paper", yref="paper", xanchor="left", yanchor="bottom", showarrow=False,
                           font=dict(size=15))
        for col, label in enumerate(labels):
            x = col / (len(labels) - 1)
            anchor = "left" if col == 0 else "right" if col == len(labels) - 1 else "center"
            fig.add_annotation(text=label, x=x, y=top, yshift=12,
                               xref="paper", yref="paper", xanchor=anchor, yanchor="bottom", showarrow=False,
                               font=dict(size=13, color="#666666"))
    fig.update_layout(title=dict(text=title, font=dict(size=18, color="#191919"),
                                 x=20 / 1200, xanchor="left", y=0.985, yanchor="top"),
                      font=dict(size=12, color="#191919"), paper_bgcolor="white",
                      width=1200, height=430 * len(models), margin=dict(l=20, r=20, t=140, b=20))
    if out.suffix == ".html":
        # Embedded plotly.js (about 4.6 MB): the page also opens without network access.
        fig.write_html(out, include_plotlyjs=True)
    else:
        fig.write_image(out)  # needs the kaleido package and Chrome


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("out", type=Path, help="output file: .html, or .pdf / .png (needs kaleido)")
    parser.add_argument("jobs", nargs="+", help="LABEL=JOB_DIR[,JOB_DIR...][@SAMPLE], at least 2, in flow order")
    parser.add_argument("--dataset", type=Path, default=DEFAULT_DATASET,
                        help="task dataset folder, to find the questions that show an image")
    parser.add_argument("--title", default="Question outcomes from setup to setup")
    args = parser.parse_args()
    if len(args.jobs) < 2:
        raise SystemExit("Give at least 2 jobs.")
    images = image_steps(args.dataset)
    labels, jobs = [], []
    for spec in args.jobs:
        label, _, job = spec.partition("=")
        job, _, sample = job.partition("@")
        labels.append(label)
        jobs.append(load_outcomes([Path(d) for d in job.split(",")], images, int(sample or 1)))
    for label, job in zip(labels, jobs):
        if job.keys() != jobs[0].keys():
            print(f"warning: {label} and {labels[0]} differ in {len(job.keys() ^ jobs[0].keys())} questions")
    # Questions come from the first column, so its job must have every task.
    for label, job in zip(labels, jobs):
        per_model = defaultdict(Counter)
        for (model, _, _), c in job.items():
            per_model[model][c] += 1
        for model, count in sorted(per_model.items()):
            print(f"{label:12} {model:12} " + "  ".join(f"{c}={count[c]}" for c in CATEGORIES if count[c]))
    plot(labels, jobs, args.out, args.title)
    print(f"wrote {args.out}")


if __name__ == "__main__":
    main()
