"""Mean and best-of-k scores per job, from Harbor's jobs/ folder.

    python baselines/summarize.py                 # all jobs in jobs/
    python baselines/summarize.py jobs/<job> ...  # only these jobs
    python baselines/summarize.py --regrade jobs/regrade-<guides> jobs/<job> ...  # with regraded scores

The hard/rest columns use the task difficulty table (baselines/difficulty.py).

For each question, "mean" averages the reward (points / max points) over its trials, and "best" takes
the highest trial. Both are then averaged over questions, so each question counts the same.
A trial without a reward (agent crash, judge failure) counts as 0 and is listed under "no reward",
so a rerun can fill it in.
"""

import argparse
import json
from collections import defaultdict
from pathlib import Path

import yaml

DIFFICULTY = Path("configs/exams/core_dev_difficulty.yaml")


def load_trials(job_dir: Path, regrade: Path | None = None) -> dict[str, list[float | None]]:
    """task name -> one reward per trial (None if the trial has no reward); regraded score where there is one."""
    rewards = defaultdict(list)
    for result_file in sorted(job_dir.glob("*/result.json")):
        result = json.loads(result_file.read_text(encoding="utf-8"))
        verifier = result.get("verifier_result") or {}
        reward = (verifier.get("rewards") or {}).get("reward")
        new = regrade / job_dir.name / result_file.parent.name / "reward.json" if regrade else None
        if new is not None and new.exists():
            reward = json.loads(new.read_text(encoding="utf-8"))["reward"]
        rewards[result["task_name"]].append(None if reward is None else float(reward))
    return rewards


def summarize(job_dir: Path, difficulty: dict[str, str], regrade: Path | None = None) -> dict | None:
    trials = load_trials(job_dir, regrade)
    if not trials:
        return None
    means, bests, missing, n_trials = {}, [], 0, 0
    for task, rewards in trials.items():
        scores = [r or 0.0 for r in rewards]
        means[task] = sum(scores) / len(scores)
        bests.append(max(scores))
        missing += rewards.count(None)
        n_trials += len(rewards)
    by = {d: [m for t, m in means.items() if difficulty.get(t) == d] for d in ("hard", "rest")}
    return {
        "job": job_dir.name,
        "questions": len(trials),
        "trials": n_trials,
        "mean": 100 * sum(means.values()) / len(means),
        "best": 100 * sum(bests) / len(bests),
        **{d: (f"{100 * sum(v) / len(v):.1f} ({len(v)})" if v else "-") for d, v in by.items()},
        "no_reward": missing,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("jobs", nargs="*", type=Path, help="job folders (default: every folder in jobs/)")
    parser.add_argument("--difficulty", type=Path, default=DIFFICULTY,
                        help="task difficulty table (baselines/difficulty.py) for the hard/rest columns")
    parser.add_argument("--regrade", type=Path, help="jobs/regrade-<guides> folder: use these scores where present")
    args = parser.parse_args()
    job_dirs = args.jobs or sorted(p for p in Path("jobs").iterdir() if p.is_dir())
    difficulty = {}
    if args.difficulty.exists():
        table = yaml.safe_load(args.difficulty.read_text(encoding="utf-8"))["tasks"]
        difficulty = {e["name"]: e["difficulty"] for e in table.values()}

    rows = [row for row in (summarize(j, difficulty, args.regrade) for j in job_dirs) if row]
    if not rows:
        print("No finished trials found.")
        return
    print("| job | questions | trials | mean % | best % | hard mean % (n) | rest mean % (n) | no reward |")
    print("|---|---:|---:|---:|---:|---:|---:|---:|")
    for r in rows:
        print(f"| {r['job']} | {r['questions']} | {r['trials']} | {r['mean']:.1f} | {r['best']:.1f} "
              f"| {r['hard']} | {r['rest']} | {r['no_reward']} |")


if __name__ == "__main__":
    main()
