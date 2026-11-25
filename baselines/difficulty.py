"""Difficulty of each core-dev task, kept as an attribute in configs/exams/core_dev_difficulty.yaml.

    python baselines/difficulty.py build --exclude gemma --regrade jobs/regrade-<guides> jobs/dev-...
    python baselines/difficulty.py tasks hard          # task names, one per line
    python baselines/difficulty.py summary             # counts per exam and question type
    uv run harbor run -c configs/baselines/common.yaml -c configs/baselines/<model>.yaml \\
        -p ../ai-scientist-dataset-item-choice/tasks/dev $(python baselines/difficulty.py flags hard)

Run the full core-dev and slice results by difficulty (summarize.py does), or pass `flags hard` to
run only the hard tasks. The table is frozen: `build` refuses to overwrite it without --force, so a
new run never moves tasks silently.

A task's score in one run is its mean reward over that run's trials (a trial without a reward
counts as 0; with --regrade, the regraded score where there is one). Runs of the same model (the
_out8k / _out16k jobs) are averaged first, so each model counts once; the score is then the
average over models. A task is "hard" if it scores below the threshold. Where a task was audited
by hand (an `audit` entry: the auditors' mean grade over the same trials), the audit decides
instead of the judge's score. `build --force` keeps existing audit entries.

The table leaves Gemma-4-31B out, so Gemma's scores are a check that "hard" holds for other models
too. The models it was built from helped decide what counts as hard for them, so their own
hard-task scores are biased low.
"""

import argparse
import json
import re
import statistics
import sys
import tomllib
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

import yaml

TASKS = Path("../ai-scientist-dataset-item-choice/tasks/dev")
TABLE = Path("configs/exams/core_dev_difficulty.yaml")
KEEP = ("audit", "note")  # hand-entered fields that survive a rebuild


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


def run_means(job_dir: Path, regrade: Path | None = None) -> dict[str, float]:
    """Harbor task name -> mean reward over this run's trials (regraded score where there is one)."""
    rewards = defaultdict(list)
    for result_file in job_dir.glob("*/result.json"):
        result = json.loads(result_file.read_text(encoding="utf-8"))
        reward = ((result.get("verifier_result") or {}).get("rewards") or {}).get("reward")
        new = regrade / job_dir.name / result_file.parent.name / "reward.json" if regrade else None
        if new is not None and new.exists():
            reward = json.loads(new.read_text(encoding="utf-8"))["reward"]
        rewards[result["task_name"]].append(float(reward or 0.0))
    return {task: statistics.mean(values) for task, values in rewards.items()}


def load_table(path: Path = TABLE) -> dict:
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def label(entry: dict, threshold: float) -> str:
    return "hard" if entry.get("audit", entry["score"]) < threshold else "rest"


def build(args) -> None:
    if args.out.exists() and not args.force:
        sys.exit(f"{args.out} exists and is frozen; pass --force to rebuild it")
    old = load_table(args.out)["tasks"] if args.out.exists() else {}
    job_dirs = args.jobs or sorted(p for p in Path("jobs").glob("dev-*") if p.is_dir())
    job_dirs = [j for j in job_dirs if not any(x in j.name for x in args.exclude)]

    tasks = load_tasks(args.tasks)
    runs = {job.name: run_means(job, args.regrade) for job in job_dirs}
    for name, means in runs.items():
        if len(means) < len(tasks):
            print(f"warning: {name} has results for {len(means)} of {len(tasks)} tasks")
    unknown = {t for means in runs.values() for t in means} - tasks.keys()
    if unknown:
        sys.exit(f"{len(unknown)} tasks in the runs are not in {args.tasks}")

    models = defaultdict(list)  # model -> its runs (output limits)
    for run in runs:
        models[re.sub(r"_out\d+k$", "", run)].append(run)
    table = {}
    for name, t in sorted(tasks.items(), key=lambda kv: kv[1]["folder"]):
        per_model = [statistics.mean(runs[r][name] for r in rs if name in runs[r])
                     for rs in models.values() if any(name in runs[r] for r in rs)]
        if not per_model:
            continue
        entry = {"score": round(statistics.mean(per_model), 3), "exam": t["exam"], "type": t["type"], "name": name}
        entry |= {k: old[t["folder"]][k] for k in KEEP if k in old.get(t["folder"], {})}
        table[t["folder"]] = {"difficulty": label(entry, args.threshold)} | entry

    doc = {"built": str(date.today()), "threshold": args.threshold, "tasks_path": args.tasks.as_posix(),
           "runs": list(runs), "regrade": args.regrade.as_posix() if args.regrade else None, "tasks": table}
    header = ("# core-dev task difficulty: written by baselines/difficulty.py build (see its docstring).\n"
              "# Frozen: edit audit/note entries by hand; rebuild only with --force.\n")
    args.out.write_text(header + yaml.safe_dump(doc, sort_keys=False, allow_unicode=True, width=120), encoding="utf-8")
    summary(argparse.Namespace(table=args.out))


def selected(table: dict, difficulty: str) -> list[str]:
    return [name for name, e in table["tasks"].items() if e["difficulty"] == difficulty]


def summary(args) -> None:
    table = load_table(args.table)
    rows = table["tasks"].values()
    hard = [e for e in rows if e["difficulty"] == "hard"]
    rest = [e for e in rows if e["difficulty"] == "rest"]
    audited = sum("audit" in e for e in rows)
    print(f"hard: {len(hard)}, rest: {len(rest)} (threshold {table['threshold']}, "
          f"{len(table['runs'])} runs, {audited} decided by hand audit)")
    print("| exam | hard | rest |\n|---|---:|---:|")
    for key in ("exam", "type"):
        if key == "type":
            print("| **by type** | | |")
        h, r = Counter(e[key] for e in hard), Counter(e[key] for e in rest)
        for k in sorted(h.keys() | r.keys()):
            print(f"| {k.replace('|', '\\|')} | {h[k]} | {r[k]} |")


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build", help="score tasks from runs and write the table")
    b.add_argument("jobs", nargs="*", type=Path, help="runs to use (default: every jobs/dev-* folder)")
    b.add_argument("--threshold", type=float, default=0.9, help="tasks scoring below this are hard")
    b.add_argument("--tasks", type=Path, default=TASKS, help="generated dev tasks")
    b.add_argument("--exclude", action="append", default=[], help="skip runs whose name contains this")
    b.add_argument("--regrade", type=Path, help="jobs/regrade-<guides> folder: use these scores where present")
    b.add_argument("--out", type=Path, default=TABLE)
    b.add_argument("--force", action="store_true", help="overwrite the frozen table (keeps audit entries)")
    for name in ("tasks", "flags"):
        s = sub.add_parser(name, help="task names" if name == "tasks" else "harbor -i flags")
        s.add_argument("difficulty", choices=["hard", "rest"])
        s.add_argument("--table", type=Path, default=TABLE)
    s = sub.add_parser("summary", help="counts per exam and type")
    s.add_argument("--table", type=Path, default=TABLE)
    args = p.parse_args()

    if args.cmd == "build":
        build(args)
    elif args.cmd == "summary":
        summary(args)
    else:
        names = selected(load_table(args.table), args.difficulty)
        print(" ".join(f"-i {n}" for n in names) if args.cmd == "flags" else "\n".join(names))


if __name__ == "__main__":
    main()
