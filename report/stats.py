"""The numbers of the report: scores, intervals, missing answers, and tokens.

Run from the repo root, with the Harbor task cache filled:

    uv run python -m report.stats

It reads jobs-report/ and prints aggregates only, never question or answer
text. Scores follow analysis.report: a missing step counts as 0 points, and a
task with several trials counts with its mean.
"""

import json
import random
from collections import Counter, defaultdict
from pathlib import Path
from statistics import fmean

from analysis.report import Tasks, short_task
from scoring import load_task_toml, step_exam_points, step_max_points

JOBS = Path("jobs-report")
SPLITS = {
    "test": {
        "A": ["setup-a-test", "screen-test-gptoss-mistral-v1"],
        "AM": ["setup-a-multistep-test"],
        "B": ["setup-b-test-opencode"],
        "C": ["setup-c-test-opencode"],
        "D": ["setup-d-test"],
    },
    "dev-hard": {
        "A": ["setup-a-train"],
        "AM": ["setup-a-multistep-train"],
        "B": ["setup-b-train-opencode"],
        "C": ["setup-c-train-opencode"],
        "D": ["setup-d-train"],
    },
}
MODELS = {"Qwen": "Qwen", "gpt-oss": "GPT-OSS", "Mistral": "Mistral"}
PAIRS = [("A", "AM"), ("AM", "B"), ("B", "C"), ("C", "D"), ("B", "D"), ("AM", "D")]
RESAMPLES = 20_000


def reasoning_tokens(step_dir: Path) -> int:
    """Reasoning tokens that OpenCode reports apart from the output tokens."""
    path = step_dir / "agent/trajectory.json"
    if not path.exists():
        return 0
    total = 0
    for step in json.loads(path.read_text())["steps"]:
        if not step.get("is_copied_context"):
            extra = (step.get("metrics") or {}).get("extra") or {}
            total += extra.get("reasoning_tokens") or 0
    return total


def answer_missing(step_dir: Path) -> bool:
    """True if the answer file of the step was not collected from the sandbox."""
    path = step_dir / "artifacts/manifest.json"
    if not path.exists():
        return False
    return any(
        e.get("source", "").startswith("/app") and e.get("status") != "ok"
        for e in json.loads(path.read_text())
    )


def load(split: str):
    """One record for each trial step: setup, model, task, trial, step, points, ..."""
    tasks, kinds, figures, records = Tasks(), {}, {}, []
    for setup, jobs in SPLITS[split].items():
        for job in jobs:
            for file in sorted((JOBS / job).glob("*/result.json")):
                result = json.loads(file.read_text())
                name = result["config"]["agent"]["model_name"]
                model = next(v for k, v in MODELS.items() if k in name)
                task = short_task(result["task_name"])
                toml = load_task_toml(result["config"]["task"])
                tasks.step_max[task] = step_max_points(toml)
                if task not in figures:
                    from harbor.models.trial.config import TaskConfig

                    root = Path(TaskConfig.model_validate(result["config"]["task"]).get_local_path())
                    figures[task] = {
                        s: "/app/images/" in (root / f"steps/{s}/instruction.md").read_text()
                        for s in tasks.step_max[task]
                    }
                for step in toml["metadata"]["steps"]:
                    kinds[task, step["name"]] = step["question_type"]
                found = {s["step_name"]: s for s in result["step_results"]}
                for step, maximum in tasks.step_max[task].items():
                    r = found.get(step) or {}
                    step_dir = file.parent / "steps" / step
                    agent = r.get("agent_result") or {}
                    records.append(
                        dict(
                            setup=setup, model=model, task=task, trial=file.parent.name, step=step,
                            max=maximum, points=step_exam_points(r, len(tasks.step_max[task])) or 0.0,
                            kind=kinds[task, step], figure=figures[task][step],
                            missing=answer_missing(step_dir),
                            tokens=(agent.get("n_input_tokens") or 0) + (agent.get("n_output_tokens") or 0),
                            cached=agent.get("n_cache_tokens") or 0,
                            reasoning=reasoning_tokens(step_dir) if setup in "BCD" else 0,
                        )
                    )
    return records


def task_scores(rows):
    """task -> (mean points over the trials, maximum points)"""
    trials, maxima = defaultdict(lambda: defaultdict(float)), defaultdict(dict)
    for r in rows:
        trials[r["task"]][r["trial"]] += r["points"]
        maxima[r["task"]][r["step"]] = r["max"]
    return {t: (fmean(v.values()), sum(maxima[t].values())) for t, v in trials.items()}


def percent(scores):
    return 100 * sum(p for p, _ in scores.values()) / sum(m for _, m in scores.values())


def interval(a, b, seed=0):
    """Change b - a in pp, with a 95 % paired bootstrap interval over the tasks."""
    names = sorted(a)
    assert names == sorted(b)
    diff = [(b[t][0] - a[t][0], a[t][1]) for t in names]
    rng = random.Random(seed)
    draws = []
    for _ in range(RESAMPLES):
        sample = rng.choices(diff, k=len(diff))
        draws.append(100 * sum(d for d, _ in sample) / sum(m for _, m in sample))
    draws.sort()
    return (
        100 * sum(d for d, _ in diff) / sum(m for _, m in diff),
        draws[int(0.025 * RESAMPLES)],
        draws[int(0.975 * RESAMPLES)],
    )


def main() -> None:
    for split, setups in SPLITS.items():
        records = load(split)
        rows = defaultdict(list)
        for r in records:
            rows[r["model"], r["setup"]].append(r)
        print(f"\n## {split}")
        questions = {(r["task"], r["step"]): r for r in records}.values()
        print("questions by type:", Counter(r["kind"] for r in questions),
              "points by type:", {k: sum(r["max"] for r in questions if r["kind"] == k) for k in {r["kind"] for r in questions}},
              "with figure:", sum(r["figure"] for r in questions), sum(r["max"] for r in questions if r["figure"]))
        print("\nmodel setup | score% | tokens M | +reasoning M | cached% | missing q% | missing pts% | key% | open% | figure% | nofig%")
        for model in MODELS.values():
            for setup in setups:
                rs = rows[model, setup]
                runs = len({r["trial"] for r in rs}) / len({r["task"] for r in rs})

                def share(sel):
                    sel = [r for r in rs if sel(r)]
                    return 100 * sum(r["points"] for r in sel) / sum(r["max"] for r in sel) if sel else float("nan")

                tokens, reasoning = (sum(r[k] for r in rs) / runs / 1e6 for k in ("tokens", "reasoning"))
                gone = [r for r in rs if r["missing"]]
                print(
                    f"{model:8}{setup:3}| {percent(task_scores(rs)):5.1f} | {tokens:6.2f} | {tokens + reasoning:6.2f} | "
                    f"{100 * sum(r['cached'] for r in rs) / sum(r['tokens'] for r in rs):4.0f} | "
                    f"{100 * len(gone) / len(rs):4.1f} | {100 * sum(r['max'] for r in gone) / sum(r['max'] for r in rs):4.1f} | "
                    f"{share(lambda r: r['kind'] != 'open_ended'):5.1f} | {share(lambda r: r['kind'] == 'open_ended'):5.1f} | "
                    f"{share(lambda r: r['figure']):5.1f} | {share(lambda r: not r['figure']):5.1f}"
                )
        print("\nchanges in pp, 95 % paired bootstrap interval over the tasks")
        for a, b in PAIRS:
            if a in setups:
                for model in MODELS.values():
                    d, lo, hi = interval(task_scores(rows[model, a]), task_scores(rows[model, b]))
                    print(f"{a:>2} -> {b:2} {model:8} {d:+5.1f} [{lo:+.1f}, {hi:+.1f}]")
        for a, b in (("GPT-OSS", "Qwen"), ("Mistral", "GPT-OSS")):
            for setup in setups:
                d, lo, hi = interval(task_scores(rows[a, setup]), task_scores(rows[b, setup]))
                print(f"{setup:>2}: {b} - {a} {d:+5.1f} [{lo:+.1f}, {hi:+.1f}]")


if __name__ == "__main__":
    main()
