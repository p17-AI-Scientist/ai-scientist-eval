"""Total score, its standard deviation, and best-of-k for each job, agent, and model, from Harbor's jobs/ folder.

    uv run python -m analysis.report                      # all jobs in jobs/
    uv run python -m analysis.report jobs/setup-b-train   # only these jobs

A setup job runs several agents: each harness with each model. The report
gives one row for each job, agent, and model.

The N tasks of a job run in sequence, and each task runs K times. A full pass
over the list is one sample of the sum of N independent task scores. So:

- "total" is the sum of the N task means (the mean reward of each task's
  trials), not their average. Its maximum is N.
- "std" is the square root of the sum of the N task variances. A task variance
  is the sample variance of its trials (divisor K - 1). A task with only one
  trial has no variance and adds 0.
- "best-of-k" is the sum of the highest trial of each task.

A trial without a reward (agent crash, judge failure) counts as 0 and is listed
under "no reward", so a rerun can fill it in.
"""

import argparse
import json
import math
import statistics
from collections import defaultdict
from pathlib import Path

# (agent name, model) -> task name -> one reward per trial (None if the trial has no reward)
Trials = dict[tuple[str, str], dict[str, list[float | None]]]


def load_trials(job_dir: Path) -> Trials:
    trials: Trials = defaultdict(lambda: defaultdict(list))
    for result_file in sorted(job_dir.glob("*/result.json")):
        result = json.loads(result_file.read_text(encoding="utf-8"))
        agent = result["config"]["agent"]
        model = (agent.get("model_name") or "").rsplit("/", 1)[-1]  # drop the provider prefix
        reward = ((result.get("verifier_result") or {}).get("rewards") or {}).get("reward")
        trials[(agent.get("name") or "", model)][result["task_name"]].append(None if reward is None else float(reward))
    return trials


def summarize(job: str, agent: str, model: str, tasks: dict[str, list[float | None]]) -> dict:
    means, variances, bests, missing, n_trials = [], [], [], 0, 0
    for rewards in tasks.values():
        scores = [r or 0.0 for r in rewards]
        means.append(statistics.fmean(scores))
        variances.append(statistics.variance(scores) if len(scores) > 1 else 0.0)
        bests.append(max(scores))
        missing += rewards.count(None)
        n_trials += len(rewards)
    return {
        "job": job,
        "agent": agent,
        "model": model,
        "tasks": len(tasks),
        "trials": n_trials,
        "k": max(len(rewards) for rewards in tasks.values()),
        "total": sum(means),
        "std": math.sqrt(sum(variances)),
        "best": sum(bests),
        "no_reward": missing,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("jobs", nargs="*", type=Path, help="job folders (default: every folder in jobs/)")
    args = parser.parse_args()
    job_dirs = args.jobs or sorted(p for p in Path("jobs").iterdir() if p.is_dir())

    rows = [
        summarize(job_dir.name, agent, model, tasks)
        for job_dir in job_dirs
        for (agent, model), tasks in sorted(load_trials(job_dir).items())
    ]
    if not rows:
        print("No finished trials found.")
        return
    print("| job | agent | model | tasks | trials | total | std | best-of-k | k | no reward |")
    print("|---|---|---|---:|---:|---:|---:|---:|---:|---:|")
    for r in rows:
        print(
            f"| {r['job']} | {r['agent']} | {r['model']} | {r['tasks']} | {r['trials']} "
            f"| {r['total']:.2f} | {r['std']:.2f} | {r['best']:.2f} | {r['k']} | {r['no_reward']} |"
        )


if __name__ == "__main__":
    main()
