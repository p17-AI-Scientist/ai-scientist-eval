"""Mean and best-of-k scores for each job, agent, and model, from Harbor's jobs/ folder.

    uv run python -m analysis.report                      # all jobs in jobs/
    uv run python -m analysis.report jobs/setup-b-train   # only these jobs

A setup job runs several agents: each harness with each model. The report
gives one row for each job, agent, and model.

For each task, "mean" averages the reward of its trials, and "best" takes the
highest trial. Both are then averaged over the tasks, so each task counts the
same. A trial without a reward (agent crash, judge failure) counts as 0 and is
listed under "no reward", so a rerun can fill it in.
"""

import argparse
import json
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
    means, bests, missing, n_trials = [], [], 0, 0
    for rewards in tasks.values():
        scores = [r or 0.0 for r in rewards]
        means.append(sum(scores) / len(scores))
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
        "mean": 100 * sum(means) / len(means),
        "best": 100 * sum(bests) / len(bests),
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
    print("| job | agent | model | tasks | trials | mean % | best-of-k % | k | no reward |")
    print("|---|---|---|---:|---:|---:|---:|---:|---:|")
    for r in rows:
        print(
            f"| {r['job']} | {r['agent']} | {r['model']} | {r['tasks']} | {r['trials']} "
            f"| {r['mean']:.1f} | {r['best']:.1f} | {r['k']} | {r['no_reward']} |"
        )


if __name__ == "__main__":
    main()
