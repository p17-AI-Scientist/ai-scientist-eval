"""Technical problems in a Harbor job, from its trial files, without an LLM.

    uv run python -m analysis.health jobs-report/setup-b-test-opencode
    uv run python -m analysis.health jobs/setup-b-train-opencode --details

Use this before `harbor analyze`: it tells if the run itself worked. It does
not tell why an answer lost points (that is the analyzer's job, see
analysis/trace_prompt.txt).

Each step of each trial gets zero or more problems. A step with no problem
ran, delivered an answer, and got a grade that all judge samples agree on.

| Problem | Evidence |
|---|---|
| trial_exception | result.json exception_info is set |
| step_exception | the step's exception_info in result.json is set |
| no_reward | steps/<step>/verifier/reward.json is absent |
| reward_invalid | result.json reward_valid is false |
| answer_missing | a manifest.json entry for /app/... has a status other than "ok" |
| answer_empty | an answer file in artifacts/app/ has only whitespace |
| judge_disagree | the judge samples of a criterion differ (agreement < 1.0) |
| guard_flagged | the judge guard found text addressed to the grader |
"""

import argparse
import json
from collections import Counter
from pathlib import Path


def _load(path: Path) -> dict | list | None:
    """Returns the parsed JSON of path, or None if path is absent or not JSON."""
    try:
        return json.loads(path.read_text())
    except (FileNotFoundError, json.JSONDecodeError):
        return None


def _exception_name(info: dict | None) -> str | None:
    return info.get("exception_type", "unknown") if info else None


def step_problems(step_dir: Path, step_result: dict | None) -> list[str]:
    """Returns the problems of one step, as 'kind' or 'kind: detail' strings.

    Args:
        step_dir: steps/<step>/ of a trial. It may lack any of its files.
        step_result: the matching entry of result.json step_results, or None
            if result.json has no entry for this step.

    Returns:
        A fresh list. It is empty if the step has no problem.
    """
    problems = []
    if name := _exception_name((step_result or {}).get("exception_info")):
        problems.append(f"step_exception: {name}")
    if not (step_dir / "verifier/reward.json").exists():
        problems.append("no_reward")
    for entry in _load(step_dir / "artifacts/manifest.json") or []:
        if entry.get("source", "").startswith("/app") and entry.get("status") != "ok":
            problems.append(f"answer_missing: {entry['source']} ({entry.get('status')})")
    app = step_dir / "artifacts/app"
    if app.is_dir():
        for f in sorted(p for p in app.rglob("*") if p.is_file()):
            if not f.read_text(errors="replace").strip():
                problems.append(f"answer_empty: {f.relative_to(app)}")
    reward = (_load(step_dir / "verifier/reward-details.json") or {}).get("reward") or {}
    for c in reward.get("criteria") or []:
        if c.get("agreement") is not None and c["agreement"] < 1.0:
            problems.append(f"judge_disagree: {c.get('name')} samples={c.get('samples')}")
    if (reward.get("guard") or {}).get("flagged"):
        problems.append("guard_flagged")
    return problems


def trial_problems(trial_dir: Path) -> dict[str, list[str]]:
    """Returns step name -> problems for one trial. Key "" holds trial-level problems.

    Only steps and the "" key that have one or more problems are in the result.
    """
    result = _load(trial_dir / "result.json") or {}
    out: dict[str, list[str]] = {}
    trial_level = []
    if name := _exception_name(result.get("exception_info")):
        trial_level.append(f"trial_exception: {name}")
    if result.get("reward_valid") is False:
        trial_level.append("reward_invalid")
    if trial_level:
        out[""] = trial_level
    by_name = {s["step_name"]: s for s in result.get("step_results") or []}
    step_names = set(by_name)
    if (trial_dir / "steps").is_dir():
        step_names |= {p.name for p in (trial_dir / "steps").iterdir() if p.is_dir()}
    for name in sorted(step_names):
        if problems := step_problems(trial_dir / "steps" / name, by_name.get(name)):
            out[name] = problems
    return out


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("job", type=Path, help="a job directory, e.g. jobs/setup-b-train")
    parser.add_argument("--details", action="store_true", help="list each trial with problems")
    args = parser.parse_args()

    trials = sorted(p.parent for p in args.job.glob("*/result.json"))
    n_steps = 0
    kinds: Counter[str] = Counter()
    by_agent: Counter[str] = Counter()
    bad_trials = {}
    for t in trials:
        result = _load(t / "result.json") or {}
        n_steps += len(result.get("step_results") or [])
        problems = trial_problems(t)
        if problems:
            bad_trials[t.name] = problems
            agent = (result.get("config") or {}).get("agent") or {}
            by_agent[f"{agent.get('name')} {agent.get('model_name')}"] += 1
        for ps in problems.values():
            kinds.update(p.split(":")[0] for p in ps)

    print(f"{args.job}: {len(trials)} trials, {n_steps} steps, {len(bad_trials)} trials with problems")
    for kind, n in kinds.most_common():
        print(f"  {kind:16} {n} steps")
    for agent, n in by_agent.most_common():
        print(f"  {n:4} trials: {agent}")
    if args.details:
        for name, problems in bad_trials.items():
            print(name)
            for step, ps in problems.items():
                for p in ps:
                    print(f"    {step or '(trial)':8} {p}")


if __name__ == "__main__":
    main()
