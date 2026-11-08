"""Split core-dev-dev into "hard" and "rest" by how well the baselines did on each task.

    python baselines/split_difficulty.py --exclude gemma      # the committed split
    python baselines/split_difficulty.py --threshold 0.8 jobs/dev-qwen_3p6_35b_out8k ...

A task's score in one run is its mean reward over that run's trials (a trial without a reward
counts as 0). Runs of the same model (the _out8k / _out16k jobs) are averaged first, so each model
counts once; the task's score is then the average over models. Tasks scoring below the threshold
are "hard". Writes two exam configs: configs/exams/core_dev_dev_hard.yaml and
configs/exams/core_dev_dev_rest.yaml.

The committed split leaves Gemma-4-31B out, so Gemma's scores on it are a check that the split
finds questions that are hard for other models too. The models it was built from helped decide
what counts as hard for them, so their own hard-split scores are biased low.
"""

import argparse
import json
import re
import statistics
import tomllib
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

TASKS = Path("../ai-scientist-dataset-item-choice/tasks/dev")
OUT = Path("configs/exams")


def load_tasks(tasks_dir: Path) -> dict[str, dict]:
    """Harbor task name -> folder name, exam, question type."""
    tasks = {}
    for toml_file in sorted(tasks_dir.glob("*/task.toml")):
        task = tomllib.loads(toml_file.read_text(encoding="utf-8"))
        tasks[task["task"]["name"]] = {
            "folder": toml_file.parent.name,
            "exam": task["metadata"]["exam"],
            "type": task["metadata"]["question_type"],
        }
    return tasks


def run_means(job_dir: Path) -> dict[str, float]:
    """Harbor task name -> mean reward over this run's trials."""
    rewards = defaultdict(list)
    for result_file in job_dir.glob("*/result.json"):
        result = json.loads(result_file.read_text(encoding="utf-8"))
        reward = ((result.get("verifier_result") or {}).get("rewards") or {}).get("reward")
        rewards[result["task_name"]].append(float(reward or 0.0))
    return {task: statistics.mean(values) for task, values in rewards.items()}


def write_config(path: Path, title: str, header: list[str], rows: list[tuple[float, dict]], tasks_dir: Path) -> None:
    command = f"harbor run -c configs/baselines/common.yaml -c configs/baselines/<model>.yaml -c {path.as_posix()}"
    lines = [
        f"# {title}",
        *[f"# {line}" for line in header],
        f"#   {command}",
        "datasets:",
        f"  - path: {tasks_dir.as_posix()}",
        "    task_names:",
    ]
    lines += [f"      - {t['folder']}  # {score:.2f} {t['type']}" for score, t in rows]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("jobs", nargs="*", type=Path, help="runs to use (default: every jobs/dev-* folder)")
    parser.add_argument("--threshold", type=float, default=0.9, help="tasks scoring below this are hard")
    parser.add_argument("--tasks", type=Path, default=TASKS, help="generated dev tasks")
    parser.add_argument("--exclude", action="append", default=[], help="skip runs whose name contains this")
    args = parser.parse_args()
    job_dirs = args.jobs or sorted(p for p in Path("jobs").glob("dev-*") if p.is_dir())
    job_dirs = [j for j in job_dirs if not any(x in j.name for x in args.exclude)]

    tasks = load_tasks(args.tasks)
    runs = {job.name: run_means(job) for job in job_dirs}
    for name, means in runs.items():
        if len(means) < len(tasks):
            print(f"warning: {name} has results for {len(means)} of {len(tasks)} tasks")
    unknown = {t for means in runs.values() for t in means} - tasks.keys()
    if unknown:
        raise SystemExit(f"{len(unknown)} tasks in the runs are not in {args.tasks}")

    models = defaultdict(list)  # model -> its runs (output limits)
    for run in runs:
        models[re.sub(r"_out\d+k$", "", run)].append(run)
    scores = {}
    for name in tasks:
        per_model = [statistics.mean(runs[r][name] for r in rs if name in runs[r])
                     for rs in models.values() if any(name in runs[r] for r in rs)]
        if per_model:
            scores[name] = statistics.mean(per_model)
    rows = sorted(((s, tasks[n]) for n, s in scores.items()), key=lambda r: r[1]["folder"])
    hard = [r for r in rows if r[0] < args.threshold]
    rest = [r for r in rows if r[0] >= args.threshold]

    header = [f"Built {date.today()} by baselines/split_difficulty.py from {len(runs)} runs of {len(models)} models:",
              *[f"  {name}" for name in runs],
              "Task score = mean reward per run, averaged over each model's runs, then over models;",
              f"hard = below {args.threshold}."]
    write_config(OUT / "core_dev_dev_hard.yaml", f"core-dev-dev, hard tasks ({len(hard)})", header, hard, args.tasks)
    write_config(OUT / "core_dev_dev_rest.yaml", f"core-dev-dev, the other tasks ({len(rest)})", header, rest, args.tasks)

    print(f"hard: {len(hard)} tasks, rest: {len(rest)} tasks (threshold {args.threshold}, "
          f"{len(runs)} runs, {len(models)} models)")
    print("| exam | hard | rest |\n|---|---:|---:|")
    h, r = Counter(t["exam"] for _, t in hard), Counter(t["exam"] for _, t in rest)
    for exam in sorted(h.keys() | r.keys()):
        print(f"| {exam.replace('|', '\\|')} | {h[exam]} | {r[exam]} |")
    print("| **by type** | | |")
    h, r = Counter(t["type"] for _, t in hard), Counter(t["type"] for _, t in rest)
    for kind in sorted(h.keys() | r.keys()):
        print(f"| {kind} | {h[kind]} | {r[kind]} |")


if __name__ == "__main__":
    main()
