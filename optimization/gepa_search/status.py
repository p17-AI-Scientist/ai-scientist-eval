"""Progress table of a GEPA search run, read from its output folder.

Command:

    uv run --group optimize python -m optimization.gepa_search.status <run name or run folder>

It prints one Markdown table: one row for the seed, one row for each finished
iteration, and one row for the iteration that runs now, with the step of each
running trial. It reads only files that the search writes, so it can run
while the search runs:

- settings.json: the train task list and max_evals. A GEPA data id is the task
  name (runs with "data_ids": "task_name") or, in older runs, the task's index
  in the train list.
- history.json: the finished trials (their count).
- gepa/candidates.json: the accepted programs; index = program index.
- gepa/run_log.json: one entry per finished iteration (parent, minibatch scores, accepted program).
- gepa/run_log.txt: the validation scores, the iteration that runs now, and the proposal texts.
- templates/ or skills/: the text of each candidate that ran, to find the ID of a proposal.
- jobs/: the trials of the last job, for the running steps.
"""

import json
import re
import sys
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from optimization.gepa_search.core.search import OUTPUT_ROOT
from optimization.harbor_io.runner import candidate_id
from scoring import load_task_toml, step_max_points

# Long task-name prefixes and their short forms in the comments.
SHORT_NAMES = {
    "applied_cryptography-fs20": "crypto",
    "digital_design_and_computer_architecture-fs23": "ddca",
    "introduction_to_machine_learning-fs20": "iml",
}
# A score change of at most this size is not listed in the comments.
CHANGE_THRESHOLD = 0.005
# Characters of the first paragraph that proposal_id compares.
MATCH_CHARS = 200

_BASE_VAL = re.compile(r"^Iteration 0: Base program full valset score: ([0-9.eE+-]+)", re.M)
_NEW_VAL = re.compile(r"^Iteration (\d+): Valset score for new program: ([0-9.eE+-]+)", re.M)
_SELECTED = re.compile(r"^Iteration (\d+): Selected program (\d+) score", re.M)
# A proposal block ends at the next "Iteration <n>:" log line or at the end of the log.
_PROPOSAL = re.compile(
    r"^Iteration (\d+): Proposed new text for \S+: (.*?)(?=^Iteration \d+: |\Z)", re.M | re.S
)
_FRONT_MATTER = re.compile(r"\A\s*---\n.*?\n---\n", re.S)


@dataclass
class Row:
    """One table row. None: not known yet, or not defined for this row.

    Attributes:
        iteration: 0 for the seed, else the GEPA iteration number (from 1).
        candidate: ID of the seed (row 0) or of the iteration's proposal.
        parent: ID of the parent program of the iteration. None for the seed.
        train_parent: Sum of the parent's minibatch scores.
        train_proposal: Sum of the proposal's minibatch scores.
        val_score: Mean validation score; only for the seed and accepted proposals.
        result: "starting prompt", "accepted", "accepted, new best", "rejected",
            "rejected (tie)" or "running".
        comments: The changed task scores and the tasks with 0 for both prompts.
    """

    iteration: int
    candidate: str | None
    parent: str | None
    train_parent: float | None
    train_proposal: float | None
    val_score: float | None
    result: str
    comments: str


@dataclass
class RunningTrial:
    """A trial of the last job without result.json. n_steps None: task.toml not found."""

    job: str
    task: str
    step: int
    n_steps: int | None
    minutes: int


def short_task(name: str) -> str:
    for prefix, short in SHORT_NAMES.items():
        if name.startswith(prefix):
            return short + name[len(prefix):]
    return name


def _normalize(text: str) -> str:
    return " ".join(text.split())


def _first_paragraph(text: str) -> str:
    text = _FRONT_MATTER.sub("", text, count=1)
    return re.split(r"\n\s*\n", text.strip(), maxsplit=1)[0]


def proposal_id(log_text_of_proposal: str, candidates: dict[str, str]) -> str | None:
    """The ID of the candidate whose text the log shows, or None.

    The log text can be cut or mixed with progress output, so only the first
    paragraph counts, at most MATCH_CHARS characters of it, with whitespace
    normalized. A leading YAML front matter (`---` ... `---`, as in SKILL.md)
    is skipped on both sides. None if no candidate or more than one matches.
    """
    key = _normalize(_first_paragraph(log_text_of_proposal))[:MATCH_CHARS]
    if not key:
        return None
    matches = [
        cid for cid, text in candidates.items()
        if _normalize(_FRONT_MATTER.sub("", text, count=1)).startswith(key)
    ]
    return matches[0] if len(matches) == 1 else None


def _read_json(path: Path, default: Any) -> Any:
    return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else default


def _candidate_texts(run_dir: Path) -> dict[str, str]:
    """ID -> text of each candidate that ran (prompt templates or SKILL.md files)."""
    texts = {p.name.split(".")[0]: p.read_text(encoding="utf-8") for p in (run_dir / "templates").glob("*.md.j2")}
    for p in (run_dir / "skills").glob("*/*/SKILL.md"):
        texts[p.parent.parent.name] = p.read_text(encoding="utf-8")
    return texts


def _job_dirs(run_dir: Path) -> list[Path]:
    jobs = run_dir / "jobs"
    return sorted((d for d in jobs.iterdir() if d.is_dir() and d.name[:3].isdigit()), key=lambda d: d.name) if jobs.is_dir() else []


def _new_ids_in_job_order(run_dir: Path, known: str) -> list[str]:
    """Candidate IDs in the order their first job ran, without `known` (the seed).

    Job folders are named NNN-<10-character ID>[-retryN]. Each proposal runs
    first as its own minibatch job, so the n-th new ID is the n-th proposal.
    """
    seen, ids = {known}, []
    for job in _job_dirs(run_dir):
        cid = job.name[4:14]
        if cid not in seen:
            seen.add(cid)
            ids.append(cid)
    return ids


def _comments(train: list[str], entry: dict[str, Any]) -> str:
    changed, zero = [], []
    for data_id, old, new in zip(entry["subsample_ids"], entry["subsample_scores"], entry["new_subsample_scores"]):
        if isinstance(data_id, str):  # task-name IDs (search.TaskLoader)
            name = short_task(data_id)
        else:  # older runs: index into the train list
            name = short_task(train[data_id]) if 0 <= data_id < len(train) else str(data_id)
        if abs(new - old) > CHANGE_THRESHOLD:
            changed.append(f"{name} {old:.2f}→{new:.2f}")
        elif old == 0 and new == 0:
            zero.append(name)
    text = ", ".join(changed)
    if zero:
        text += ("; " if text else "") + "0 for both: " + ", ".join(zero)
    return text


def iteration_rows(run_dir: Path) -> list[Row]:
    """The seed row, one row per finished iteration, and a row for a running iteration."""
    settings = _read_json(run_dir / "settings.json", {})
    train = settings.get("train") or []
    programs = [candidate_id(next(iter(p.values()))) for p in _read_json(run_dir / "gepa" / "candidates.json", [])]
    finished = _read_json(run_dir / "gepa" / "run_log.json", [])
    log_path = run_dir / "gepa" / "run_log.txt"
    log = log_path.read_text(encoding="utf-8", errors="replace") if log_path.is_file() else ""

    base = _BASE_VAL.search(log)
    val_by_iteration = {int(n): float(v) for n, v in _NEW_VAL.findall(log)}
    proposals = {int(n): text for n, text in _PROPOSAL.findall(log)}
    texts = _candidate_texts(run_dir)
    seed = programs[0] if programs else None
    # Fallback for a proposal whose log text matches no single candidate: the
    # n-th iteration with a proposal block ran the n-th new candidate ID.
    by_order = dict(zip(sorted(proposals), _new_ids_in_job_order(run_dir, seed)))

    def program(index: int | None) -> str | None:
        return programs[index] if index is not None and 0 <= index < len(programs) else None

    rows = [Row(0, seed, None, None, None, float(base.group(1)) if base else None, "starting prompt", "")]
    best = rows[0].val_score
    for entry in finished:
        n = entry["i"] + 1
        old, new = sum(entry["subsample_scores"]), sum(entry["new_subsample_scores"])
        accepted = entry.get("new_program_idx") is not None
        candidate = None
        if n in proposals:
            candidate = proposal_id(proposals[n], texts) or by_order.get(n)
        val = val_by_iteration.get(n) if accepted else None
        if accepted:
            result = "accepted, new best" if val is not None and (best is None or val > best) else "accepted"
            if val is not None and (best is None or val > best):
                best = val
        else:
            result = "rejected (tie)" if abs(new - old) <= 1e-9 else "rejected"
        rows.append(Row(n, candidate, program(entry["selected_program_candidate"]), old, new, val, result,
                        _comments(train, entry)))

    selected = {int(n): int(k) for n, k in _SELECTED.findall(log)}
    last_done = finished[-1]["i"] + 1 if finished else 0
    running = max(selected, default=0)
    if running > last_done:
        rows.append(Row(running, None, program(selected[running]), None, None, None, "running", ""))
    return rows


def running_trials(run_dir: Path, now: float) -> list[RunningTrial]:
    """The trials of the last job that have steps/ but no result.json, by task name."""
    jobs = _job_dirs(run_dir)
    if not jobs:
        return []
    trials = []
    for trial in sorted(d for d in jobs[-1].iterdir() if d.is_dir()):
        steps_dir = trial / "steps"
        if (trial / "result.json").exists() or not steps_dir.is_dir():
            continue
        steps = [d for d in steps_dir.iterdir() if d.is_dir()]
        if not steps:
            continue
        task_config = _read_json(trial / "config.json", {}).get("task") or {}
        try:
            n_steps = len(step_max_points(load_task_toml(task_config)))
        except FileNotFoundError:
            n_steps = None
        newest = max(d.stat().st_mtime for d in steps)
        trials.append(RunningTrial(jobs[-1].name, Path(task_config.get("path", trial.name)).name, len(steps),
                                   n_steps, int((now - newest) // 60)))
    return sorted(trials, key=lambda t: t.task)


def render(rows: list[Row], running: list[RunningTrial], n_trials: int, max_evals: int) -> str:
    """The trial count line and the Markdown table."""
    lines = [
        f"Trials: {n_trials} of {max_evals}",
        "",
        "| Iteration | Candidate | Train: parent prompt → proposal | Validation score | Result | Comments/details |",
        "|---|---|---|---|---|---|",
    ]
    for row in rows:
        if row.result == "running":
            candidate = f"(parent `{row.parent}`)"
            train = "running"
            comments = "; ".join(
                f"{short_task(t.task)} step {t.step} of {t.n_steps if t.n_steps is not None else '?'}, {t.minutes} min"
                for t in running
            )
        else:
            candidate = f"`{row.candidate}`" if row.candidate else "?"
            train = "—" if row.iteration == 0 or row.train_parent is None else f"{row.train_parent:.2f} → {row.train_proposal:.2f}"
            comments = row.comments
        val = f"{row.val_score:.3f}" if row.val_score is not None else "—"
        lines.append(f"| {row.iteration} | {candidate} | {train} | {val} | {row.result} | {comments} |")
    return "\n".join(lines)


def main(argv: list[str]) -> None:
    """Print the table of the run named in argv[0]: a folder path, or a name under jobs/gepa/.

    Raises:
        SystemExit: No argument, or the run folder has no settings.json.
    """
    if len(argv) != 1:
        raise SystemExit("Usage: python -m optimization.gepa_search.status <run name or run folder>")
    run_dir = Path(argv[0]) if Path(argv[0]).is_dir() else OUTPUT_ROOT / argv[0]
    settings_path = run_dir / "settings.json"
    if not settings_path.is_file():
        raise SystemExit(f"{settings_path} not found. Give a run name under {OUTPUT_ROOT}/ or a run folder.")
    settings = _read_json(settings_path, {})
    n_trials = len(_read_json(run_dir / "history.json", []))
    print(render(iteration_rows(run_dir), running_trials(run_dir, time.time()), n_trials, settings.get("max_evals", 0)))


if __name__ == "__main__":
    main(sys.argv[1:])
