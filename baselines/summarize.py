"""Mean and best-of-k scores per job, from Harbor's jobs/ folder.

    python baselines/summarize.py                 # all jobs in jobs/
    python baselines/summarize.py jobs/<job> ...  # only these jobs

For each question, "mean" averages the reward (points / max points) over its trials, and "best" takes
the highest trial. Both are then averaged over questions, so each question counts the same.
A trial without a reward (agent crash, judge failure) counts as 0 and is listed under "no reward",
so a rerun can fill it in.
"""

import argparse
import json
from collections import defaultdict
from pathlib import Path


def load_trials(job_dir: Path) -> dict[str, list[float | None]]:
    """task name -> one reward per trial (None if the trial has no reward)."""
    rewards = defaultdict(list)
    for result_file in sorted(job_dir.glob("*/result.json")):
        result = json.loads(result_file.read_text(encoding="utf-8"))
        verifier = result.get("verifier_result") or {}
        reward = (verifier.get("rewards") or {}).get("reward")
        rewards[result["task_name"]].append(None if reward is None else float(reward))
    return rewards


def summarize(job_dir: Path) -> dict | None:
    trials = load_trials(job_dir)
    if not trials:
        return None
    means, bests, missing, n_trials = [], [], 0, 0
    for rewards in trials.values():
        scores = [r or 0.0 for r in rewards]
        means.append(sum(scores) / len(scores))
        bests.append(max(scores))
        missing += rewards.count(None)
        n_trials += len(rewards)
    return {
        "job": job_dir.name,
        "questions": len(trials),
        "trials": n_trials,
        "mean": 100 * sum(means) / len(means),
        "best": 100 * sum(bests) / len(bests),
        "no_reward": missing,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("jobs", nargs="*", type=Path, help="job folders (default: every folder in jobs/)")
    args = parser.parse_args()
    job_dirs = args.jobs or sorted(p for p in Path("jobs").iterdir() if p.is_dir())

    rows = [row for row in map(summarize, job_dirs) if row]
    if not rows:
        print("No finished trials found.")
        return
    print("| job | questions | trials | mean % | best % | no reward |")
    print("|---|---:|---:|---:|---:|---:|")
    for r in rows:
        print(f"| {r['job']} | {r['questions']} | {r['trials']} | {r['mean']:.1f} | {r['best']:.1f} | {r['no_reward']} |")


if __name__ == "__main__":
    main()
