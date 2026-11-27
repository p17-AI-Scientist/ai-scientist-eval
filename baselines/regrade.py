"""Re-grade finished trials with generated grading guides added to the judge's rubric.

    set -a; . ./.env; set +a
    uv run python baselines/regrade.py --rubrics rubrics/glm-5.3 \
        --jobs dev-qwen_3p6_35b_out8k dev-deepseek_v4p1_flash_1017_out8k
    uv run python baselines/regrade.py --rubrics rubrics/glm-5.3 --summary   # compare only

Grades exactly as the verifier does (same RewardKit version, same /app and /tests paths, same judge
settings from configs/baselines/common.yaml), in a local Docker container, but with the task's
tests/judge.toml changed: the guide from rubrics/<name>/<task>.json is appended to the "## Rubric"
section of the criterion. Only trials of tasks that have a guide are graded. Results go to
jobs/regrade-<name>/<job>/<trial>/ (reward.json, reward-details.json); old scores stay untouched.

The judge shares the API key's rate limit (15 requests/min) with running jobs; --interval spaces
the gradings out (each one is `samples` judge calls).
"""

import argparse
import concurrent.futures as cf
import json
import os
import shutil
import statistics
import subprocess
import sys
import tempfile
import threading
import time
import tomllib
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
IMAGE = "eval-rewardkit:0.2.3"
DOCKERFILE = "FROM python:3.12-slim\nRUN pip install --no-cache-dir harbor-rewardkit==0.2.3\n"


GUIDE_HEADER = "## Grading guide (use together with the reference solution)"


def guide_markdown(g: dict) -> str:
    """The guide as the extra rubric text the judge reads."""
    lines = [GUIDE_HEADER,
             ("Award the points below. Answers listed under 'Accepted variants' are fully correct and get full "
              "credit. Never deduct for the items under 'Do not deduct for'. Deduct only for real errors or "
              "for missing parts the question asks for."), "", "Key points:"]
    lines += [f"- {k.get('part', '')}: {k.get('points')} points if {k.get('award_if', '')}" for k in g.get("key_points", [])]
    for title, field in (("Accepted variants (full credit)", "accepted_variants"), ("Do not deduct for", "do_not_deduct")):
        if g.get(field):
            lines += ["", f"{title}:"] + [f"- {x}" for x in g[field]]
    if g.get("deductions"):
        lines += ["", "Deductions for real errors:"] + [f"- {d.get('error', '')}: -{d.get('points')}" for d in g["deductions"]]
    return "\n".join(lines)


def toml_str(s: str) -> str:
    return json.dumps(s, ensure_ascii=False)  # a JSON string is a valid TOML basic string


def write_judge_toml(src: Path, dst: Path, guide: dict) -> None:
    d = tomllib.loads(src.read_text())
    out = ["[judge]"]
    for k, v in d["judge"].items():
        out.append(f"{k} = {json.dumps(v, ensure_ascii=False)}")
    for c in d["criterion"]:
        out += ["", "[[criterion]]"]
        for k, v in c.items():
            if k == "description":  # a task from guided_tasks.py already has a guide: replace it
                v = v.split("\n\n" + GUIDE_HEADER)[0].rstrip() + "\n\n" + guide_markdown(guide) + "\n"
            out.append(f"{k} = {toml_str(v) if isinstance(v, str) else json.dumps(v)}")
    dst.write_text("\n".join(out) + "\n")


def judge_env() -> dict[str, str]:
    env = yaml.safe_load((ROOT / "configs" / "baselines" / "common.yaml").read_text())["verifier"]["env"]
    out = {k: os.path.expandvars(str(v)) for k, v in env.items()}
    unset = [k for k, v in out.items() if "$" in v]
    if unset:
        sys.exit(f"unset variables in verifier env: {unset}; run `set -a; . ./.env; set +a` first")
    out["REWARDKIT_JUDGE"] = out["JUDGE_MODEL"]
    return out


def trials(jobs: list[str], tasks: set[str]):
    for job in jobs:
        for res in sorted((ROOT / "jobs" / job).glob("*/result.json")):
            r = json.loads(res.read_text())
            task = Path(r["config"]["task"]["path"])
            task = task if task.is_absolute() else (ROOT / task).resolve()
            if task.name in tasks and (r.get("verifier_result") or {}).get("rewards") is not None:
                yield job, res.parent, task, r["verifier_result"]["rewards"].get("reward", 0)


def grade(trial: Path, task: Path, guide: dict | None, out: Path, env: dict, image: str = IMAGE) -> float:
    with tempfile.TemporaryDirectory() as tmp:
        tests = Path(tmp) / "tests"
        shutil.copytree(task / "tests", tests)
        if guide is not None:  # None: the original judge.toml, to measure judge noise
            write_judge_toml(task / "tests" / "judge.toml", tests / "judge.toml", guide)
        app = trial / "artifacts" / "app"
        if not app.is_dir():  # no answer file: RewardKit sees an empty /app, as in the real run
            app = Path(tmp) / "app"
            app.mkdir()
        logs = Path(tmp) / "logs"
        logs.mkdir()
        cmd = ["docker", "run", "--rm", "-v", f"{tests}:/tests:ro", "-v", f"{app.resolve()}:/app:ro",
               "-v", f"{logs}:/logs/verifier"]
        for k, v in env.items():
            cmd += ["-e", f"{k}={v}"]
        cmd += [image, "rewardkit", "/tests", "--mcl", "1"]
        p = subprocess.run(cmd, check=False, capture_output=True, text=True, timeout=1800)
        if p.returncode != 0 or not (logs / "reward.json").exists():
            raise RuntimeError(f"rewardkit exit {p.returncode}")
        out.mkdir(parents=True, exist_ok=True)
        for f in logs.iterdir():
            shutil.copy(f, out / f.name)
    return json.loads((out / "reward.json").read_text())["reward"]


def summary(out_root: Path, jobs: list[str], tasks: set[str]) -> None:
    rows = []
    for job, trial, task, old in trials(jobs, tasks):
        f = out_root / job / trial.name / "reward.json"
        if f.exists():
            rows.append((job, task.name, old, json.loads(f.read_text())["reward"]))
    if not rows:
        print("nothing regraded yet")
        return
    print(f"{'job':40s} {'trials':>6s} {'old':>6s} {'new':>6s}  up / same / down")
    for job in jobs:
        rs = [r for r in rows if r[0] == job]
        if rs:
            up = sum(r[3] > r[2] + 1e-9 for r in rs)
            down = sum(r[3] < r[2] - 1e-9 for r in rs)
            print(f"{job:40s} {len(rs):6d} {100 * statistics.mean(r[2] for r in rs):6.1f} "
                  f"{100 * statistics.mean(r[3] for r in rs):6.1f}  {up} / {len(rs) - up - down} / {down}")
    by_task = {}
    for _, t, old, new in rows:
        by_task.setdefault(t, []).append(new - old)
    moved = sorted(by_task.items(), key=lambda kv: -abs(statistics.mean(kv[1])))[:10]
    print("\nlargest mean change per task (points of 100):")
    for t, d in moved:
        print(f"  {t:55s} {100 * statistics.mean(d):+6.1f}  (n={len(d)})")


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--rubrics", type=Path, required=True)
    p.add_argument("--jobs", nargs="+", default=["dev-qwen_3p6_35b_out8k", "dev-deepseek_v4p1_flash_1017_out8k"])
    p.add_argument("--interval", type=float, default=30.0, help="seconds between gradings")
    p.add_argument("--workers", type=int, default=1, help="gradings in parallel")
    p.add_argument("--summary", action="store_true")
    p.add_argument("--tasks", nargs="+", help="only these tasks")
    p.add_argument("--no-guide", action="store_true",
                   help="regrade with the original judge.toml (noise control) -> jobs/regrade-noguide")
    p.add_argument("--image", default=IMAGE, help="RewardKit image (e.g. a patched judge)")
    p.add_argument("--out-suffix", default="", help="appended to the output folder, to keep a variant apart")
    args = p.parse_args(argv)
    rubrics = args.rubrics if args.rubrics.is_absolute() else ROOT / args.rubrics
    guides = {}
    for f in rubrics.glob("*.json"):
        rec = json.loads(f.read_text())
        if not rec.get("checks"):  # only guides whose points add up
            guides[rec["task"]] = None if args.no_guide else rec["guide"]
    if args.tasks:
        guides = {t: g for t, g in guides.items() if t in args.tasks}
    out_root = ROOT / "jobs" / ("regrade-noguide" if args.no_guide else f"regrade-{rubrics.name}{args.out_suffix}")
    if args.summary:
        summary(out_root, args.jobs, set(guides))
        return 0

    if args.image == IMAGE and subprocess.run(["docker", "image", "inspect", IMAGE], check=False, capture_output=True).returncode != 0:
        subprocess.run(["docker", "build", "-q", "-t", IMAGE, "-"], input=DOCKERFILE, text=True, check=True)
    env = judge_env()
    todo = [t for t in trials(args.jobs, set(guides))
            if not (out_root / t[0] / t[1].name / "reward.json").exists()]
    print(f"{len(guides)} guides; {len(todo)} trials to regrade -> {out_root.relative_to(ROOT)}", flush=True)
    gate, next_at, done = threading.Lock(), [0.0], [0]

    def one(item):
        job, trial, task, old = item
        with gate:  # start gradings at most every --interval seconds (shared rate limit)
            time.sleep(max(0.0, next_at[0] - time.time()))
            next_at[0] = time.time() + args.interval
        try:
            new = grade(trial, task, guides[task.name], out_root / job / trial.name, env, args.image)
            msg, ok = f"{old:.3f} -> {new:.3f}", True
        except (RuntimeError, subprocess.TimeoutExpired) as e:
            msg, ok = f"FAILED ({type(e).__name__}: {e})", False
        with gate:
            done[0] += 1
            print(f"  [{done[0]}/{len(todo)}] {job} {trial.name}  {msg}", flush=True)
        return ok

    with cf.ThreadPoolExecutor(args.workers) as ex:
        failed = sum(not ok for ok in ex.map(one, todo))
    summary(out_root, args.jobs, set(guides))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
