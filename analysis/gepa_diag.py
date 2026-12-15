"""Step-level tables for Harbor jobs and summaries of GEPA prompt-search runs.

    uv run python -m analysis.gepa_diag steps JOB_DIR [--model SUBSTR] [--failed]
    uv run python -m analysis.gepa_diag compare JOB_A JOB_B [--model SUBSTR]
    uv run python -m analysis.gepa_diag gepa RUN_DIR [RUN_DIR ...] [--baseline JOB_DIR]
    uv run python -m analysis.gepa_diag adopt RUN_DIR --config SEARCH_YAML [--top 2] [--samples 3]

`steps`: one row for each step of each trial: exam points, maximum points,
grader kind, failure class.
`compare`: the same tasks of two jobs, for each model: the task points of
both jobs and the steps whose points changed.
`gepa`: for each run, the proposals (accepted or not, minibatch sums), the
validation score of each candidate on each validation task, and with
--baseline the score of the same model on the same task in another job.
`adopt`: Harbor configs to re-run the seed, the Setup B prompt and the best
candidates of a finished run on its validation tasks, several times each
(see adoption_configs).

Exam points follow the `scoring` package (the same rule as analysis/report.py
and the GEPA search). The output never prints judge text, because the judge
text can quote the reference solution.

Failure classes of a step with less than full points:
- "crash": the agent step raised an exception (for example NonZeroAgentExitCodeError).
- "no_file": the agent wrote no file to /app/answers/ in this step.
- "wrong": an answer file exists, but the grader gave less than full points.
- "ungraded": the step has no verifier result.
"""

import argparse
import json
import re
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from scoring import load_task_toml, step_exam_points, step_max_points

EXAM_ABBREVIATIONS = {
    "applied_cryptography": "crypto",
    "digital_design_and_computer_architecture": "ddca",
    "introduction_to_machine_learning": "iml",
}


@dataclass(frozen=True)
class StepRow:
    """One graded (or ungraded) step of one trial.

    `points` is None when the step has no verifier result. `max_points` is
    None when task.toml gives no maximum for the step.
    """

    job: str
    model: str
    task: str
    step: str
    points: float | None
    max_points: float | None
    grader: str  # "llm", "programmatic" or "?"
    has_answer_file: bool
    exception: str | None
    in_tokens: int
    out_tokens: int

    @property
    def full(self) -> bool:
        if self.points is None or self.max_points is None:
            return False
        return self.points >= self.max_points - 1e-6

    @property
    def failure(self) -> str:
        """"" for a step with full points; otherwise the failure class (see module doc)."""
        if self.full:
            return ""
        if self.exception:
            return "crash"
        if self.points is None:
            return "ungraded"
        return "wrong" if self.has_answer_file else "no_file"


def short_task(task: str) -> str:
    for long, short in EXAM_ABBREVIATIONS.items():
        task = task.replace(long, short)
    return task


def short_model(model: str) -> str:
    return model.split("/")[-1]


_STEP_MAX_CACHE: dict[str, dict[str, float | None]] = {}


def _task_step_max(result: dict[str, Any]) -> dict[str, float | None]:
    task = result["task_id"]["path"]
    if task not in _STEP_MAX_CACHE:
        _STEP_MAX_CACHE[task] = step_max_points(load_task_toml(result["config"]["task"]))
    return _STEP_MAX_CACHE[task]


def _grader_kind(step_dir: Path) -> str:
    details = step_dir / "verifier" / "reward-details.json"
    if not details.is_file():
        return "?"
    return json.loads(details.read_text()).get("reward", {}).get("kind", "?")


def load_steps(job_dir: Path) -> list[StepRow]:
    """All steps of all trials in job_dir (trial folders hold a result.json)."""
    rows: list[StepRow] = []
    for result_path in sorted(job_dir.glob("*/result.json")):
        trial_dir = result_path.parent
        result = json.loads(result_path.read_text())
        if "task_id" not in result:
            continue
        step_max = _task_step_max(result)
        by_name = {s["step_name"]: s for s in result.get("step_results") or []}
        for name, maximum in step_max.items():
            step = by_name.get(name, {})
            step_dir = trial_dir / "steps" / name
            answers = step_dir / "artifacts" / "app" / "answers"
            agent = step.get("agent_result") or {}
            exception = (step.get("exception_info") or {}).get("exception_type")
            rows.append(
                StepRow(
                    job=job_dir.name,
                    model=short_model(result["agent_info"]["model_info"]["name"]),
                    task=result["task_id"]["path"].split("/")[-1],
                    step=name,
                    points=step_exam_points(step, len(step_max)) if step else None,
                    max_points=maximum,
                    grader=_grader_kind(step_dir),
                    has_answer_file=answers.is_dir() and any(answers.iterdir()),
                    exception=exception,
                    in_tokens=agent.get("n_input_tokens") or 0,
                    out_tokens=agent.get("n_output_tokens") or 0,
                )
            )
    return rows


def _fmt(x: float | None) -> str:
    return "-" if x is None else f"{x:g}"


def cmd_steps(args: argparse.Namespace) -> None:
    rows = [r for r in load_steps(Path(args.job)) if args.model.lower() in r.model.lower()]
    if args.failed:
        rows = [r for r in rows if not r.full]
    print("| model | task | step | points | max | grader | failure | in tok | out tok |")
    print("|---|---|---|---:|---:|---|---|---:|---:|")
    for r in sorted(rows, key=lambda r: (r.model, r.task, r.step)):
        print(
            f"| {r.model} | {short_task(r.task)} | {r.step} | {_fmt(r.points)} | {_fmt(r.max_points)} "
            f"| {r.grader} | {r.failure} | {r.in_tokens} | {r.out_tokens} |"
        )


def _index(rows: list[StepRow]) -> dict[tuple[str, str], dict[str, StepRow]]:
    """(model, task) -> step -> row."""
    out: dict[tuple[str, str], dict[str, StepRow]] = defaultdict(dict)
    for r in rows:
        out[(r.model, r.task)][r.step] = r
    return out


def cmd_compare(args: argparse.Namespace) -> None:
    a, b = _index(load_steps(Path(args.job_a))), _index(load_steps(Path(args.job_b)))
    models = sorted({m for m, _ in a} & {m for m, _ in b})
    for model in models:
        if args.model.lower() not in model.lower():
            continue
        tasks = sorted(t for m, t in a.keys() & b.keys() if m == model)
        sum_a = sum(r.points or 0 for t in tasks for r in a[(model, t)].values())
        sum_b = sum(r.points or 0 for t in tasks for r in b[(model, t)].values())
        tok_a = sum(r.in_tokens for t in tasks for r in a[(model, t)].values())
        tok_b = sum(r.in_tokens for t in tasks for r in b[(model, t)].values())
        fail_a = _failure_counts([r for t in tasks for r in a[(model, t)].values()])
        fail_b = _failure_counts([r for t in tasks for r in b[(model, t)].values()])
        print(f"\n## {model}: {len(tasks)} tasks, A={sum_a:.2f} B={sum_b:.2f} (B-A={sum_b - sum_a:+.2f})")
        print(f"input tokens A={tok_a / 1e6:.2f}M B={tok_b / 1e6:.2f}M; failures A={fail_a} B={fail_b}\n")
        print("| task | step | A points | B points | max | Δ | A failure | B failure |")
        print("|---|---|---:|---:|---:|---:|---|---|")
        for task in tasks:
            for step in a[(model, task)]:
                ra, rb = a[(model, task)][step], b[(model, task)].get(step)
                if rb is None or abs((ra.points or 0) - (rb.points or 0)) < 1e-6:
                    continue
                delta = (rb.points or 0) - (ra.points or 0)
                print(
                    f"| {short_task(task)} | {step} | {_fmt(ra.points)} | {_fmt(rb.points)} "
                    f"| {_fmt(ra.max_points)} | {delta:+g} | {ra.failure} | {rb.failure} |"
                )


def _failure_counts(rows: list[StepRow]) -> dict[str, int]:
    counts: dict[str, int] = defaultdict(int)
    for r in rows:
        if r.failure:
            counts[r.failure] += 1
    return dict(counts)


_ITER = re.compile(r"^Iteration (\d+): (.*)$")


def parse_run_log(path: Path) -> list[dict[str, Any]]:
    """One dict for each GEPA proposal in run_log.txt.

    Keys: iteration, parent (program index), accepted (bool), old/new
    (minibatch sums of parent and child), val (validation mean of an
    accepted child, else None).
    """
    proposals: dict[int, dict[str, Any]] = {}
    for line in path.read_text(errors="replace").splitlines():
        m = _ITER.match(line)
        if not m:
            continue
        it, text = int(m.group(1)), m.group(2)
        p = proposals.setdefault(it, {"iteration": it, "parent": None, "accepted": None, "old": None, "new": None, "val": None})
        if mm := re.match(r"Selected program (\d+)", text):
            p["parent"] = int(mm.group(1))
        elif mm := re.match(r"New subsample score ([\d.]+) is not better than old score ([\d.]+)", text):
            p.update(accepted=False, new=float(mm.group(1)), old=float(mm.group(2)))
        elif mm := re.match(r"Accepted candidate \(subsample score ([\d.]+) -> ([\d.]+)\)", text):
            p.update(accepted=True, old=float(mm.group(1)), new=float(mm.group(2)))
        elif mm := re.match(r"Val aggregate for new program: ([\d.]+)", text):
            p["val"] = float(mm.group(1))
    return [p for i, p in sorted(proposals.items()) if i > 0 and p["accepted"] is not None]


def gepa_val_subscores(run: Path, val: list[str]) -> dict[str, dict[str, float]]:
    """candidate ID -> val task -> the score that GEPA stored for ranking.

    Reads <run>/gepa/gepa_state.bin (needs the `gepa` package to unpickle).
    Runs with settings "data_ids" = "task_name" use the task names as IDs.
    Older runs number the validation tasks 0..len(val)-1 in the order of `val`.
    Returns {} if the state file does not exist.
    """
    import hashlib
    import pickle

    path = run / "gepa" / "gepa_state.bin"
    if not path.is_file():
        return {}
    state = pickle.loads(path.read_bytes())
    out: dict[str, dict[str, float]] = {}
    for candidate, subscores in zip(state["program_candidates"], state["prog_candidate_val_subscores"], strict=True):
        text = next(iter(candidate.values()))
        cid = hashlib.sha256(text.encode()).hexdigest()[:10]  # = optimization.harbor_io.runner.candidate_id
        out[cid] = {(val[i] if isinstance(i, int) else i): score for i, score in subscores.items()}
    return out


def _baseline_scores(job_dir: Path) -> dict[tuple[str, str], float]:
    """(model, task) -> exam points / max points of the task, from another job."""
    out: dict[tuple[str, str], float] = {}
    for (model, task), steps in _index(load_steps(job_dir)).items():
        total = sum(r.max_points or 0 for r in steps.values())
        out[(model, task)] = sum(r.points or 0 for r in steps.values()) / total if total else 0.0
    return out


def cmd_gepa(args: argparse.Namespace) -> None:
    baseline = _baseline_scores(Path(args.baseline)) if args.baseline else {}
    for run in map(Path, args.runs):
        settings = json.loads((run / "settings.json").read_text())
        model = short_model(settings["model"])
        history = json.loads((run / "history.json").read_text())
        summary = json.loads((run / "summary.json").read_text())
        proposals = parse_run_log(run / "gepa" / "run_log.txt")
        n_trials = len(history)
        accepted = [p for p in proposals if p["accepted"]]
        print(f"\n# {run.name} ({model})")
        print(
            f"trials={n_trials} (budget {settings['max_evals']}), proposals={len(proposals)}, "
            f"accepted on minibatch={len(accepted)}, minibatch={settings['minibatch']}, "
            f"train={len(settings['train'])} tasks, val={len(settings['val'])} tasks"
        )
        print("\n| iter | parent | minibatch parent→child | accepted | val mean |")
        print("|---:|---:|---|---|---:|")
        for p in proposals:
            print(
                f"| {p['iteration']} | {p['parent']} | {p['old']:g}→{p['new']:g} | "
                f"{'yes' if p['accepted'] else 'no'} | {_fmt(p['val'] and round(p['val'], 3))} |"
            )
        # Validation matrix: candidate x val task. "measured" comes from the
        # Harbor trials in history.json; "GEPA" is what GEPA used to rank.
        scores: dict[str, dict[str, float]] = defaultdict(dict)
        for h in history:
            scores[h["candidate"]][h["task"]] = h["score"]
        val = settings["val"]
        cands = [c["id"] for c in summary["candidates"]]
        gepa_val = gepa_val_subscores(run, val)
        head = " | ".join(short_task(t) for t in val)
        print("\nValidation scores. A cell 'x!y' means: GEPA used x, but no Harbor trial of this")
        print("candidate on this task gave x (y = the measured score, '-' = never ran).")
        print(f"\n| candidate | GEPA val mean | measured val mean | {head} |")
        print("|---|---:|---:|" + "---:|" * len(val))
        if baseline:
            row = [baseline.get((model, t)) for t in val]
            known = [x for x in row if x is not None]
            mean = sum(known) / len(known) if known else None
            print(f"| baseline ({Path(args.baseline).name}) | | {_fmt(mean and round(mean, 3))} | "
                  + " | ".join(_fmt(x if x is None else round(x, 2)) for x in row) + " |")
        for c in summary["candidates"]:
            mark = " (seed)" if c["id"] == cands[0] else (" (best)" if c["id"] == summary["best"] else "")
            cells, measured = [], []
            for t in val:
                real = scores[c["id"]].get(t)
                used = gepa_val.get(c["id"], {}).get(t)
                if real is not None:
                    measured.append(real)
                if used is not None and (real is None or abs(used - real) > 1e-6):
                    cells.append(f"{used:.2f}!{_fmt(real if real is None else round(real, 2))}")
                else:
                    cells.append(_fmt(real if real is None else round(real, 2)))
            mean = sum(measured) / len(measured) if measured else None
            print(f"| {c['id']}{mark} | {c['val_score']:.3f} | {_fmt(mean and round(mean, 3))} "
                  f"({len(measured)}/{len(val)}) | " + " | ".join(cells) + " |")
        if baseline:
            train_rows = [(t, baseline.get((model, t)), scores[cands[0]].get(t)) for t in settings["train"]]
            print("\nTrain tasks, baseline job vs seed candidate (only tasks the seed ran):")
            print("\n| train task | baseline | seed |")
            print("|---|---:|---:|")
            for t, b, s in train_rows:
                if s is not None:
                    print(f"| {short_task(t)} | {_fmt(b if b is None else round(b, 2))} | {round(s, 2)} |")


SETUP_B_PROMPT = "configs/prompts/no_web_prompt_setup_b.md.j2"


def adoption_configs(run: Path, search_config: Path, top: int, samples: int) -> dict[str, dict[str, Any]]:
    """Harbor configs that re-run the prompts of a finished search on its validation tasks.

    One config for each prompt: "seed" (the start candidate), "setup-b" (the
    Setup B prompt), and the `top` candidates with the highest GEPA validation
    score that are not the seed ("cand-<id>"). Each config is the search
    config without its `gepa` section, with n_samples = `samples`, only the
    validation tasks of the run, and job name "<run>-adopt-<label>".

    A prompt is adopted only if its mean over the samples is higher than
    both "seed" and "setup-b" by more than the spread of the samples.

    Returns a fresh dict: label -> config. Writes nothing.
    """
    import yaml

    settings = json.loads((run / "settings.json").read_text())
    summary = json.loads((run / "summary.json").read_text())
    base = yaml.safe_load(search_config.read_text())
    base.pop("gepa", None)
    seed_id = summary["candidates"][0]["id"]
    ranked = sorted((c for c in summary["candidates"] if c["id"] != seed_id), key=lambda c: -c["val_score"])
    prompts = {"seed": settings["seed"], "setup-b": SETUP_B_PROMPT}
    for c in ranked[:top]:
        prompts[f"cand-{c['id']}"] = str(run / "templates" / f"{c['id']}.md.j2")
    out: dict[str, dict[str, Any]] = {}
    for label, prompt_path in prompts.items():
        config = json.loads(json.dumps(base))  # deep copy
        config["job_name"] = f"{run.name}-adopt-{label}"
        config["n_samples"] = samples
        config["agents"][0].setdefault("kwargs", {})["prompt_template_path"] = prompt_path
        config["datasets"][0]["task_names"] = list(settings["val"])
        out[label] = config
    return out


def cmd_adopt(args: argparse.Namespace) -> None:
    import yaml

    run = Path(args.run)
    out_dir = run / "adoption"
    out_dir.mkdir(exist_ok=True)
    jobs = []
    for label, config in adoption_configs(run, Path(args.config), args.top, args.samples).items():
        path = out_dir / f"{label}.yaml"
        path.write_text(yaml.safe_dump(config, sort_keys=False))
        jobs.append(config["job_name"])
        print(f"uv run harbor run -y --env-file .env -c {path}")
    print("uv run python -m analysis.report " + " ".join(f"jobs/{j}" for j in jobs))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(required=True)
    p = sub.add_parser("steps", help="step table of one job")
    p.add_argument("job")
    p.add_argument("--model", default="", help="only models whose name contains this text")
    p.add_argument("--failed", action="store_true", help="only steps with less than full points")
    p.set_defaults(func=cmd_steps)
    p = sub.add_parser("compare", help="step changes from job A to job B")
    p.add_argument("job_a")
    p.add_argument("job_b")
    p.add_argument("--model", default="")
    p.set_defaults(func=cmd_compare)
    p = sub.add_parser("gepa", help="summary of GEPA runs")
    p.add_argument("runs", nargs="+")
    p.add_argument("--baseline", help="a Harbor job with the same models on the same tasks")
    p.set_defaults(func=cmd_gepa)
    p = sub.add_parser("adopt", help="write Harbor configs that re-run the seed, Setup B and the best candidates")
    p.add_argument("run", help="the GEPA run folder, for example jobs/gepa/qwen-dev-hard-2")
    p.add_argument("--config", required=True, help="the search config of the run")
    p.add_argument("--top", type=int, default=2, help="number of candidates besides the seed")
    p.add_argument("--samples", type=int, default=3, help="trials of each task")
    p.set_defaults(func=cmd_adopt)
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
