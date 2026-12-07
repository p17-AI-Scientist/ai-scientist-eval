"""Exam points, their standard deviation, tokens, per-exam scores, and setup deltas, from Harbor's jobs/ folder.

    uv run python -m analysis.report                      # all jobs in jobs/
    uv run python -m analysis.report jobs/setup-b-train   # only these jobs

A setup job runs several agents: each harness with each model. The report
prints three tables:

1. One row for each job, agent, and model.
2. The same, split by exam.
3. Setup deltas (B - A, C - B, D - C) on the same split and model. B - A
   compares each Setup B harness with the bare model. C - B and D - C also
   need the same harness. Only the tasks that both jobs ran are compared.

Points: a task has steps (exam parts), and the verifier gives the points of
each step. The points of a trial are the sum of its step points. Harbor's own
trial "points" is the mean over the steps that finished, so it is not used. A
step without a result (agent crash, judge failure) counts as 0, and the trial
is listed under "incomplete", so a rerun can fill it in. The maximum points of
a step are points / reward, from any trial in the loaded jobs with reward > 0.

The N tasks of a job run in sequence, and each task runs K times. A full pass
over the list is one sample of the sum of N independent task scores. So:

- "k" is the smallest number of trials of a task. It is K if every task ran
  K times.
- "mean" is the sum of the N task means (the mean points of each task's
  trials), not their average: the expected points of one full pass.
- "std" is the square root of the sum of the N task variances. A task variance
  is the sample variance of its trials (divisor K - 1). A task with only one
  trial has no variance and adds 0.
- "total" is the sum of the maximum points of the N tasks. A "≥" means that some
  steps never got points, so their maximum is not known.
- "max@k" is the expected sum of the best of k trials of each task, with the
  k trials drawn at random from the task's trials. It is the sum over the N
  tasks of unbiased_max_at_k(). If every task has exactly k trials, it is the
  sum of the highest trial of each task. max@k is an upper bound for a real
  system: it assumes that something picks the best of k answers without error.
- Each of these is also given in % of "total". If "total" is not
  fully known ("≥"), the % is an upper bound ("≤").
- "in tokens" and "out tokens" are the sums of the N task means of the tokens
  the agent used (all steps). Input tokens include cached tokens. They take
  the place of a cost, because the endpoint does not give prices.

The std of a delta is the square root of the sum of the two variances. The %
of a delta is in percentage points (pp) of the maximum points of the common
tasks. A "*" means that this maximum is not fully known, so the size of the
pp value is an upper bound.
"""

import argparse
import json
import math
import re
import statistics
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path

SETUPS = "abcd"


@dataclass
class Trial:
    started_at: str
    # step name -> (points, reward); None if the step has no result
    steps: dict[str, tuple[float, float] | None] = field(default_factory=dict)
    tokens_in: int = 0
    tokens_out: int = 0


# (agent name, model) -> task name -> trials
Trials = dict[tuple[str, str], dict[str, list[Trial]]]


def short_task(task_name: str) -> str:
    return task_name.rsplit("/", 1)[-1]  # drop the dataset prefix


def exam_of(task: str) -> str:
    """network-security-hs14-p10 -> network-security-hs14"""
    return re.sub(r"-p\d+(-.*)?$", "", task)


def _rewards(verifier_result: dict | None) -> tuple[float, float] | None:
    rewards = (verifier_result or {}).get("rewards") or {}
    if rewards.get("reward") is None:
        return None
    reward = float(rewards["reward"])
    return float(rewards.get("points", reward)), reward


def _add_tokens(trial: Trial, agent_result: dict | None) -> None:
    trial.tokens_in += (agent_result or {}).get("n_input_tokens") or 0
    trial.tokens_out += (agent_result or {}).get("n_output_tokens") or 0


def load_trials(job_dir: Path) -> Trials:
    trials: Trials = defaultdict(lambda: defaultdict(list))
    for result_file in sorted(job_dir.glob("*/result.json")):
        result = json.loads(result_file.read_text(encoding="utf-8"))
        agent = result["config"]["agent"]
        model = (agent.get("model_name") or "").rsplit("/", 1)[-1]  # drop the provider prefix
        trial = Trial(started_at=result.get("started_at") or "")
        _add_tokens(trial, result.get("agent_result"))
        if result.get("step_results"):
            for step in result["step_results"]:
                trial.steps[step["step_name"]] = _rewards(step.get("verifier_result"))
                _add_tokens(trial, step.get("agent_result"))
        else:  # a task with one step
            trial.steps[""] = _rewards(result.get("verifier_result"))
        trials[(agent.get("name") or "", model)][short_task(result["task_name"])].append(trial)
    for tasks in trials.values():
        for task_trials in tasks.values():
            task_trials.sort(key=lambda t: t.started_at)
    return trials


@dataclass
class Tasks:
    """What every loaded trial says about each task: its steps and their maximum points."""

    steps: dict[str, set[str]] = field(default_factory=lambda: defaultdict(set))
    step_max: dict[tuple[str, str], float] = field(default_factory=dict)

    def add(self, trials: Trials) -> None:
        for tasks in trials.values():
            for task, task_trials in tasks.items():
                for trial in task_trials:
                    for step, result in trial.steps.items():
                        self.steps[task].add(step)
                        if result is not None and result[1] > 0:
                            key = (task, step)
                            self.step_max[key] = max(self.step_max.get(key, 0.0), round(result[0] / result[1], 6))

    def max_points(self, task: str) -> tuple[float, bool]:
        """(known maximum points of the task, True if every step's maximum is known)"""
        maxima = [self.step_max.get((task, step)) for step in self.steps[task]]
        return sum(m for m in maxima if m is not None), None not in maxima


def unbiased_max_at_k(scores: list[float], k: int) -> float:
    """Unbiased estimate of the expected best score of k trials of one task.

    The k trials are a random subset, without replacement, of the n given
    trials. For scores of 0 and 1 only, the result is the standard pass@k
    (Chen et al. 2021, [Evaluating Large Language Models Trained on
    Code](https://arxiv.org/abs/2107.03374)).

    Args:
        scores: points of each of the n trials of one task; n >= 1. Not changed.
        k: number of trials to take the best of; 1 <= k <= n.

    Returns:
        The mean, over all C(n, k) subsets of k trials, of the highest score
        in the subset. k = 1 gives the mean of `scores`, k = n gives the
        maximum. The result never decreases as k increases.

    Raises:
        ValueError: if k < 1 or k > n.

    Takes O(n log n) time.
    """
    n = len(scores)
    if not 1 <= k <= n:
        raise ValueError(f"k must be in [1, {n}], got {k}")
    # With the scores in ascending order, the i-th score (1-based) is the
    # maximum of exactly C(i - 1, k - 1) subsets: the subsets that contain it
    # and k - 1 of the i - 1 scores below it.
    return sum(math.comb(i, k - 1) * s for i, s in enumerate(sorted(scores))) / math.comb(n, k)


@dataclass
class TaskStats:
    points: list[float]
    mean: float
    var: float
    tokens_in: float
    tokens_out: float
    trials: int
    incomplete: int


def task_stats(task: str, task_trials: list[Trial], tasks: Tasks) -> TaskStats:
    points, incomplete = [], 0
    for trial in task_trials:
        results = [trial.steps.get(step) for step in tasks.steps[task]]
        points.append(sum(r[0] for r in results if r is not None))
        incomplete += None in results
    return TaskStats(
        points=points,
        mean=statistics.fmean(points),
        var=statistics.variance(points) if len(points) > 1 else 0.0,
        tokens_in=statistics.fmean(t.tokens_in for t in task_trials),
        tokens_out=statistics.fmean(t.tokens_out for t in task_trials),
        trials=len(task_trials),
        incomplete=incomplete,
    )


def total(stats: dict[str, TaskStats], tasks: Tasks) -> dict:
    maxima = [tasks.max_points(task) for task in stats]
    # max@k needs k trials of every task, so k is the fewest trials of a task.
    k = min(s.trials for s in stats.values())
    return {
        "tasks": len(stats),
        "k": k,
        "points": sum(s.mean for s in stats.values()),
        "std": math.sqrt(sum(s.var for s in stats.values())),
        "max": sum(m for m, _ in maxima),
        "max_known": all(known for _, known in maxima),
        "max_at_k": sum(unbiased_max_at_k(s.points, k) for s in stats.values()),
        "incomplete": sum(s.incomplete for s in stats.values()),
        "tokens_in": sum(s.tokens_in for s in stats.values()),
        "tokens_out": sum(s.tokens_out for s in stats.values()),
    }


def fmt_max(row: dict) -> str:
    return f"{'' if row['max_known'] else '≥'}{row['max']:.2f}"


def fmt_points(value: float, row: dict, delta: bool = False, signed: bool = False) -> str:
    """15.75 (68.5%), or 15.75 (≤68.5%) if the maximum is not fully known.
    For a delta: +8.75 (+38.0 pp), or +8.75 (+38.0 pp*) if the maximum is not fully known."""
    sign = "+" if signed else ""
    if not row["max"]:
        return f"{value:{sign}.2f}"
    pct = f"{100 * value / row['max']:{sign}.1f}"
    if delta:
        return f"{value:{sign}.2f} ({pct} pp{'' if row['max_known'] else '*'})"
    return f"{value:.2f} ({'' if row['max_known'] else '≤'}{pct}%)"


def fmt_tokens(n: float) -> str:
    return f"{n / 1e6:.2f}M" if n >= 1e6 else f"{n / 1e3:.1f}k"


def print_table(header: list[str], align: str, rows: list[list]) -> None:
    print("| " + " | ".join(header) + " |")
    print("|" + "|".join("---:" if a == "r" else "---" for a in align) + "|")
    for row in rows:
        print("| " + " | ".join(str(cell) for cell in row) + " |")
    print()


def setup_of(job: str) -> tuple[str, str] | None:
    """setup-b-train -> ("b", "train"); setup-a-test-1 -> ("a", "test")"""
    match = re.match(r"setup-([a-d])-(train|test)\b", job)
    return (match[1], match[2]) if match else None


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("jobs", nargs="*", type=Path, help="job folders (default: every folder in jobs/)")
    args = parser.parse_args()
    job_dirs = args.jobs or sorted(p for p in Path("jobs").iterdir() if p.is_dir())

    jobs = {job_dir.name: load_trials(job_dir) for job_dir in job_dirs}
    tasks = Tasks()
    for trials in jobs.values():
        tasks.add(trials)
    # job -> (agent, model) -> task -> stats
    stats = {
        job: {
            key: {task: task_stats(task, task_trials, tasks) for task, task_trials in by_task.items()}
            for key, by_task in sorted(trials.items())
        }
        for job, trials in jobs.items()
    }
    if not any(stats.values()):
        print("No finished trials found.")
        return

    rows = []
    for job, by_agent in stats.items():
        for (agent, model), by_task in by_agent.items():
            r = total(by_task, tasks)
            rows.append([
                job, agent, model, r["tasks"], r["k"], fmt_points(r["points"], r), fmt_points(r["std"], r),
                fmt_points(r["max_at_k"], r), fmt_max(r), fmt_tokens(r["tokens_in"]), fmt_tokens(r["tokens_out"]), r["incomplete"],
            ])  # fmt: skip
    print("## Totals\n")
    print_table(
        ["job", "agent", "model", "tasks", "k", "mean", "std", "max@k", "total", "in tokens", "out tokens",
         "incomplete"],
        "lllrrrrrrrrr",
        rows,
    )  # fmt: skip

    rows = []
    for job, by_agent in stats.items():
        for (agent, model), by_task in by_agent.items():
            by_exam: dict[str, dict[str, TaskStats]] = defaultdict(dict)
            for task, s in by_task.items():
                by_exam[exam_of(task)][task] = s
            for exam, exam_tasks in sorted(by_exam.items()):
                r = total(exam_tasks, tasks)
                rows.append([exam, job, agent, model, r["tasks"], r["k"], fmt_points(r["points"], r), fmt_points(r["std"], r),
                             fmt_points(r["max_at_k"], r), fmt_max(r), fmt_tokens(r["tokens_in"]),
                             fmt_tokens(r["tokens_out"]), r["incomplete"]])  # fmt: skip
    rows.sort(key=lambda row: row[0])  # group by exam; a stable sort keeps the job, agent, and model order
    print("## By exam\n")
    print_table(["exam", "job", "agent", "model", "tasks", "k", "mean", "std", "max@k", "total", "in tokens", "out tokens",
                 "incomplete"], "llllrrrrrrrrr", rows)  # fmt: skip

    rows = []
    for later_job, later in stats.items():
        later_setup = setup_of(later_job)
        if later_setup is None or later_setup[0] == "a":
            continue
        earlier_setup = (SETUPS[SETUPS.index(later_setup[0]) - 1], later_setup[1])
        for earlier_job, earlier in stats.items():
            if setup_of(earlier_job) != earlier_setup:
                continue
            for (agent, model), later_tasks in later.items():
                for (earlier_agent, earlier_model), earlier_tasks in earlier.items():
                    if earlier_model != model or (earlier_setup[0] != "a" and earlier_agent != agent):
                        continue
                    common = sorted(later_tasks.keys() & earlier_tasks.keys())
                    if not common:
                        continue
                    delta = sum(later_tasks[t].mean - earlier_tasks[t].mean for t in common)
                    std = math.sqrt(sum(later_tasks[t].var + earlier_tasks[t].var for t in common))
                    maxima = [tasks.max_points(t) for t in common]
                    row = {"max": sum(m for m, _ in maxima), "max_known": all(k for _, k in maxima)}
                    name = f"{later_setup[0].upper()} - {earlier_setup[0].upper()}"
                    rows.append([later_setup[1], name, later_job, earlier_job, agent, model, len(common),
                                 fmt_points(delta, row, delta=True, signed=True), fmt_points(std, row, delta=True)])  # fmt: skip
    print("## Setup deltas\n")
    if rows:
        print_table(["split", "delta", "job", "minus job", "agent", "model", "tasks", "Δ points", "std"],
                    "llllllrrr", rows)  # fmt: skip
    else:
        print("No pair of setup-<x>-<split> jobs found.\n")


if __name__ == "__main__":
    main()
