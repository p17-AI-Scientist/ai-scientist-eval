"""Print the tables of baselines/results_core_dev.md from the baseline jobs.

    python baselines/results_tables.py --regrade jobs/regrade-glm-5.3+kimi-k3.1-pro

Scores are % of points, each question counting the same. A trial without a reward counts as 0.
With --regrade, LLM-judged trials use their regraded (guided) score. "best-of-k" takes a question's
best of its first k trials by start time. Hard/rest come from the difficulty table. The threshold
table recomputes, for other cut-offs, how many questions would be hard.
"""

import argparse
import json
import re
import statistics
import sys
from collections import defaultdict
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from difficulty import TABLE, TASKS, load_tasks

RUNS = [("Qwen3.6-35B-A3B", "8k", "dev-qwen_3p6_35b_out8k"),
        ("Qwen3.6-35B-A3B", "16k", "dev-qwen_3p6_35b_out16k"),
        ("DeepSeek V4.1 Flash", "8k", "dev-deepseek_v4p1_flash_1017_out8k"),
        ("DeepSeek V4.1 Flash", "16k*", "dev-deepseek_v4p1_flash_1017_out16k"),
        ("Gemma-4-31B", "8k*", "dev-gemma_4_31b_out8k")]
SHORT = {"dev-qwen_3p6_35b_out8k": "Qwen3.6 8k", "dev-qwen_3p6_35b_out16k": "Qwen3.6 16k",
         "dev-deepseek_v4p1_flash_1017_out8k": "DeepSeek 8k", "dev-deepseek_v4p1_flash_1017_out16k": "DeepSeek 16k*",
         "dev-gemma_4_31b_out8k": "Gemma 8k*"}
THRESHOLDS = [0.5, 0.6, 0.7, 0.75, 0.8, 0.85, 0.9, 0.95, 1.0]


def trials(job: str, regrade: Path | None) -> dict[str, list[float]]:
    """task name -> rewards in start order."""
    rows = defaultdict(list)
    for f in Path("jobs", job).glob("*/result.json"):
        r = json.loads(f.read_text(encoding="utf-8"))
        reward = ((r.get("verifier_result") or {}).get("rewards") or {}).get("reward")
        new = regrade / job / f.parent.name / "reward.json" if regrade else None
        if new is not None and new.exists():
            reward = json.loads(new.read_text(encoding="utf-8"))["reward"]
        rows[r["task_name"]].append((r["started_at"], float(reward or 0.0)))
    return {t: [x for _, x in sorted(v)] for t, v in rows.items()}


def pct(values) -> str:
    values = list(values)
    return f"{100 * statistics.mean(values):.1f}" if values else "–"


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--regrade", type=Path)
    args = p.parse_args()
    meta = load_tasks(TASKS)
    diff = {e["name"]: e["difficulty"] for e in yaml.safe_load(TABLE.read_text(encoding="utf-8"))["tasks"].values()}
    data = {job: trials(job, args.regrade) for _, _, job in RUNS}
    means = {job: {t: statistics.mean(v) for t, v in d.items()} for job, d in data.items()}

    print("| model | max output | trials | mean | best-of-2 | best-of-3 | hard mean | rest mean |")
    print("|---|---|---:|---:|---:|---:|---:|---:|")
    for model, out, job in RUNS:
        d, m = data[job], means[job]
        best = {k: pct(max(v[:k]) for v in d.values()) for k in (2, 3)}
        if "*" in out:
            best[3] = "–"
        print(f"| {model} | {out} | {sum(map(len, d.values()))} | {pct(m.values())} | {best[2]} | {best[3]} "
              f"| {pct(x for t, x in m.items() if diff[t] == 'hard')} | {pct(x for t, x in m.items() if diff[t] == 'rest')} |")

    for key, title in (("exam", "exam"), ("type", "question type")):
        print(f"\nMean % by {title}:\n")
        print(f"| {title} | questions | " + " | ".join(SHORT[j] for _, _, j in RUNS) + " |")
        print("|---|---:|" + "---:|" * len(RUNS))
        groups = defaultdict(list)
        for name, t in meta.items():
            groups[t[key]].append(name)
        for g in sorted(groups):
            cells = [pct(means[j][t] for t in groups[g] if t in means[j]) for _, _, j in RUNS]
            print(f"| {g.replace('|', '\\|')} | {len(groups[g])} | " + " | ".join(cells) + " |")

    # threshold table: per-model score without Gemma (the table's rule), Gemma on it, and simpler rules
    jobs = [j for _, _, j in RUNS]
    models = defaultdict(list)
    for j in jobs:
        if "gemma" not in j:
            models[re.sub(r"_out\d+k$", "", j)].append(j)
    per_model = {t: statistics.mean(statistics.mean(means[j][t] for j in js if t in means[j]) for js in models.values())
                 for t in meta}
    no16 = [j for j in jobs if "16k" not in j]
    print("\n| threshold | per model, without Gemma | Gemma on hard % | Gemma on rest % "
          "| average, 5 runs | min, 5 runs | average, without 16k | min, without 16k |")
    print("|---:|---:|---:|---:|---:|---:|---:|---:|")
    gemma = means["dev-gemma_4_31b_out8k"]
    for th in THRESHOLDS:
        hard = {t for t, s in per_model.items() if s < th}
        cols = []
        for js in (jobs, no16):
            run_scores = {t: [means[j][t] for j in js if t in means[j]] for t in meta}
            cols += [sum(statistics.mean(v) < th for v in run_scores.values() if v),
                     sum(min(v) < th for v in run_scores.values() if v)]
        print(f"| < {th:g} | {len(hard)} | {pct(gemma[t] for t in hard if t in gemma)} "
              f"| {pct(gemma[t] for t in meta if t not in hard and t in gemma)} | " + " | ".join(map(str, cols)) + " |")


if __name__ == "__main__":
    main()
