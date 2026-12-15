"""Black-box tests for optimization/gepa_search/status.py (progress table of a GEPA search run).

Run: uv run --group optimize --with pytest pytest tests/test_gepa_status.py -q

Each test names the specification item it checks:
- PID: proposal_id
- ROWS: iteration_rows
- RUN: running_trials
- RENDER: render
- CLI: python -m optimization.gepa_search.status <run>

All run folders are fakes built in tmp_path. The scoring functions that need
Harbor's task cache are patched.
"""

import importlib
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

import scoring
from optimization.harbor_io.runner import candidate_id

REPO_ROOT = Path(__file__).resolve().parents[1]

TRAIN = [
    "applied_cryptography-fs20-t1",  # data id 0, short name "crypto-t1"
    "digital_design_and_computer_architecture-fs23-t2",  # data id 1, "ddca-t2"
    "introduction_to_machine_learning-fs20-t3",  # data id 2, "iml-t3"
    "other_task",  # data id 3, short name unchanged
]

SEED = "You are a careful exam solver.\n\n{{ instruction }}\n"
P1 = (
    "Solve each step in order and state the final answer\n"
    "clearly at the end.\n\nCheck units.\n\n{{ instruction }}\n"
)
P2 = "Read the whole question before answering any step.\n\n{{ instruction }}\n"
P3 = "List the given values first, then solve.\n\n{{ instruction }}\n"
P4 = "Write the final answer in the exact format asked.\n\n{{ instruction }}\n"

HEADER = (
    "| Iteration | Candidate | Train: parent prompt → proposal "
    "| Validation score | Result | Comments/details |"
)


# ---------- helpers ----------


@pytest.fixture
def status():
    """The module under test, imported per test so each test reports its own result."""
    return importlib.import_module("optimization.gepa_search.status")


def write_json(path: Path, data) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data), encoding="utf-8")


def make_run(
    run_dir: Path,
    programs: list[str],
    log_text: str,
    run_log: list[dict] | None = None,
    templates: list[str] = (),
    max_evals: int = 30,
) -> Path:
    """A fake prompt-search run folder. run_log None = no gepa/run_log.json."""
    write_json(run_dir / "settings.json", {"train": TRAIN, "max_evals": max_evals})
    write_json(
        run_dir / "gepa" / "candidates.json",
        [{"current_candidate": text} for text in programs],
    )
    (run_dir / "gepa" / "run_log.txt").write_text(log_text, encoding="utf-8")
    if run_log is not None:
        write_json(run_dir / "gepa" / "run_log.json", run_log)
    for text in templates:
        path = run_dir / "templates" / f"{candidate_id(text)}.md.j2"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    return run_dir


def as_tuple(row) -> tuple:
    """The contract fields of a Row; floats rounded to cancel summation noise."""

    def r(value):
        return None if value is None else round(value, 6)

    return (
        row.iteration,
        row.candidate,
        row.parent,
        r(row.train_parent),
        r(row.train_proposal),
        r(row.val_score),
        row.result,
    )


def table_cells(text: str) -> list[list[str]]:
    """Body rows of the Markdown table as stripped cells (header and separator removed)."""
    lines = [line for line in text.splitlines() if line.strip().startswith("|")]
    rows = [[c.strip() for c in line.strip().strip("|").split("|")] for line in lines]
    return [
        cells
        for cells in rows[1:]
        if not all(set(c) <= set("-: ") for c in cells)
    ]


# Main scenario: 4 finished iterations and a 5th one running.
MAIN_LOG = """\
Iteration 0: Base program full valset score: 0.5
Iteration 1: Selected program 0 score: 0.5
Iteration 1: Proposed new text for current_candidate: Solve each step in order and state the final answer
clearly at the end.

Check units.

{{ instruction }}
Iteration 1: New subsample score 1.0 is better than old score 0.5. Continue to full eval.
Iteration 1: Valset score for new program: 0.6
Iteration 2: Selected program 1 score: 0.6
Iteration 2: Proposed new text for current_candidate: Read the whole question before answering any step.

 50%|#####     | 10/20 [00:10<00:10]
{{ instruction }}
Iteration 2: New subsample score 0.753 is not better than old score 1.75, skipping
Iteration 3: Selected program 1 score: 0.6
Iteration 3: Proposed new text for current_candidate: List the given values first, then solve.

{{ instruction }}
Iteration 4: Selected program 0 score: 0.5
Iteration 4: Proposed new text for current_candidate: Write the final answer in the exact format asked.

{{ instruction }}
Iteration 4: Valset score for new program: 0.6
Iteration 5: Selected program 2 score: 0.6
"""

MAIN_RUN_LOG = [
    # Iteration 1: accepted, highest validation score so far.
    {"i": 0, "selected_program_candidate": 0, "subsample_ids": [0, 1, 3],
     "subsample_scores": [0.5, 0.0, 0.0], "new_subsample_scores": [1.0, 0.0, 0.0],
     "new_program_idx": 1},
    # Iteration 2: rejected; new_program_idx absent; 0.5 -> 0.503 is under 0.005.
    {"i": 1, "selected_program_candidate": 1, "subsample_ids": [2, 0, 1],
     "subsample_scores": [1.0, 0.25, 0.5], "new_subsample_scores": [0.0, 0.25, 0.503]},
    # Iteration 3: rejected with equal sums; new_program_idx None.
    {"i": 2, "selected_program_candidate": 1, "subsample_ids": [1, 3],
     "subsample_scores": [0.5, 0.25], "new_subsample_scores": [0.25, 0.5],
     "new_program_idx": None},
    # Iteration 4: accepted, validation score equal to the best (not strictly higher).
    {"i": 3, "selected_program_candidate": 0, "subsample_ids": [0],
     "subsample_scores": [0.5], "new_subsample_scores": [1.0], "new_program_idx": 2},
]


@pytest.fixture
def main_run(tmp_path) -> Path:
    return make_run(
        tmp_path / "run",
        programs=[SEED, P1, P4],
        log_text=MAIN_LOG,
        run_log=MAIN_RUN_LOG,
        templates=[SEED, P1, P2, P3, P4],
    )


# ---------- proposal_id ----------


def test_proposal_id_returns_cid_of_candidate_whose_text_matches_log_text(status):
    """PID: the full log text of a candidate identifies that candidate."""
    candidates = {"aaa": P1, "bbb": P2}
    assert status.proposal_id(P1, candidates) == "aaa"


def test_proposal_id_returns_none_when_no_candidate_matches(status):
    """PID: no candidate starts with the first paragraph -> None."""
    candidates = {"aaa": P1, "bbb": P2}
    assert status.proposal_id(P3, candidates) is None


def test_proposal_id_returns_none_when_two_candidates_share_the_first_paragraph(status):
    """PID: more than one match -> None."""
    candidates = {
        "aaa": "Rule one.\n\nVariant A.\n",
        "bbb": "Rule one.\n\nVariant B.\n",
    }
    assert status.proposal_id("Rule one.\n\nVariant A.\n", candidates) is None


def test_proposal_id_matches_log_text_cut_inside_the_first_paragraph(status):
    """PID: a log text cut before the first blank line is a prefix of the candidate."""
    candidates = {"aaa": P1, "bbb": P2}
    assert status.proposal_id(P1[:30], candidates) == "aaa"


def test_proposal_id_ignores_progress_lines_after_blank_line_and_whitespace_changes(status):
    """PID: only the first paragraph counts; whitespace is normalized; at most 200 chars compared."""
    long_paragraph = " ".join(f"word{n}" for n in range(80))  # about 480 chars
    candidate = long_paragraph.replace(" word40 ", "\n  word40 ") + "\n\nTail.\n"
    log_text = (
        long_paragraph.replace("word3 ", "word3   \t")[:300]  # cut after 300 chars
        + "\n\n 45%|####      | 9/20 [00:09<00:11]\nIteration 3: Running\n"
    )
    candidates = {"aaa": candidate, "bbb": P2}
    assert status.proposal_id(log_text, candidates) == "aaa"


# ---------- iteration_rows ----------


def test_iteration_rows_seed_only_has_base_valset_score(status, tmp_path):
    """ROWS: row 0 is the seed with the base valset score; no run_log.json = no iterations."""
    run = make_run(
        tmp_path / "run", [SEED],
        "Iteration 0: Base program full valset score: 0.42\n", templates=[SEED],
    )
    rows = status.iteration_rows(run)
    assert [as_tuple(r) for r in rows] == [
        (0, candidate_id(SEED), None, None, None, 0.42, "starting prompt"),
    ]


def test_iteration_rows_seed_val_score_is_none_before_base_score_is_logged(status, tmp_path):
    """ROWS: val_score of the seed is None if the base valset score is not logged yet."""
    run = make_run(tmp_path / "run", [SEED], "Starting GEPA\n", templates=[SEED])
    rows = status.iteration_rows(run)
    assert [as_tuple(r) for r in rows] == [
        (0, candidate_id(SEED), None, None, None, None, "starting prompt"),
    ]


def test_iteration_rows_reports_accepted_rejected_tie_new_best_and_running(status, main_run):
    """ROWS: one row per finished iteration, result labels, new best, running row."""
    rows = status.iteration_rows(main_run)
    assert [as_tuple(r) for r in rows] == [
        (0, candidate_id(SEED), None, None, None, 0.5, "starting prompt"),
        (1, candidate_id(P1), candidate_id(SEED), 0.5, 1.0, 0.6, "accepted, new best"),
        (2, candidate_id(P2), candidate_id(P1), 1.75, 0.753, None, "rejected"),
        (3, candidate_id(P3), candidate_id(P1), 0.75, 0.75, None, "rejected (tie)"),
        (4, candidate_id(P4), candidate_id(SEED), 0.5, 1.0, 0.6, "accepted"),
        (5, None, candidate_id(P4), None, None, None, "running"),
    ]


def test_iteration_rows_comments_list_changed_tasks_and_zero_for_both(status, main_run):
    """ROWS: comments format, short task names, 0.005 threshold, "0 for both" part."""
    comments = [r.comments for r in status.iteration_rows(main_run)[1:]]
    assert comments == [
        "crypto-t1 0.50→1.00; 0 for both: ddca-t2, other_task",
        "iml-t3 1.00→0.00",
        "ddca-t2 0.50→0.25, other_task 0.25→0.50",
        "crypto-t1 0.50→1.00",
        "",
    ]


def test_iteration_rows_candidate_is_none_when_log_has_no_proposed_text(status, tmp_path):
    """ROWS: no "Proposed new text" block for the iteration -> candidate None."""
    log = (
        "Iteration 0: Base program full valset score: 0.5\n"
        "Iteration 1: Selected program 0 score: 0.5\n"
    )
    run_log = [{"i": 0, "selected_program_candidate": 0, "subsample_ids": [3],
                "subsample_scores": [0.5], "new_subsample_scores": [0.25]}]
    run = make_run(tmp_path / "run", [SEED], log, run_log, templates=[SEED, P2])
    rows = status.iteration_rows(run)
    assert [as_tuple(r) for r in rows] == [
        (0, candidate_id(SEED), None, None, None, 0.5, "starting prompt"),
        (1, None, candidate_id(SEED), 0.5, 0.25, None, "rejected"),
    ]


def test_iteration_rows_comments_use_task_name_data_ids(status, tmp_path):
    """ROWS: runs with settings "data_ids" = "task_name" have task names as data IDs (not list indexes)."""
    log = (
        "Iteration 0: Base program full valset score: 0.5\n"
        "Iteration 1: Selected program 0 score: 0.5\n"
    )
    run_log = [{"i": 0, "selected_program_candidate": 0,
                "subsample_ids": ["applied_cryptography-fs20-t1", "introduction_to_machine_learning-fs20-t3"],
                "subsample_scores": [0.5, 0.0], "new_subsample_scores": [1.0, 0.0]}]
    run = make_run(tmp_path / "run", [SEED], log, run_log, templates=[SEED, P2])
    rows = status.iteration_rows(run)
    assert rows[1].comments == "crypto-t1 0.50→1.00; 0 for both: iml-t3"


def test_iteration_rows_finds_proposal_text_in_skills_folder(status, tmp_path):
    """ROWS: in a skill search, candidate texts come from skills/<cid>/<skill>/SKILL.md."""
    skill_seed = "Solve exam tasks one step at a time.\n\nUse the tools.\n"
    skill_new = "Plan the whole answer before the first step.\n\nUse the tools.\n"
    log = (
        "Iteration 0: Base program full valset score: 0.5\n"
        "Iteration 1: Selected program 0 score: 0.5\n"
        "Iteration 1: Proposed new text for current_candidate: "
        "Plan the whole answer before the first step.\n\nUse the tools.\n"
        "Iteration 1: Valset score for new program: 0.7\n"
    )
    run_log = [{"i": 0, "selected_program_candidate": 0, "subsample_ids": [0],
                "subsample_scores": [0.0], "new_subsample_scores": [1.0],
                "new_program_idx": 1}]
    run = make_run(tmp_path / "run", [skill_seed, skill_new], log, run_log)
    for text in (skill_seed, skill_new):
        path = run / "skills" / candidate_id(text) / "exam-solver" / "SKILL.md"
        path.parent.mkdir(parents=True)
        path.write_text(text, encoding="utf-8")
    rows = status.iteration_rows(run)
    assert as_tuple(rows[1]) == (
        1, candidate_id(skill_new), candidate_id(skill_seed), 0.0, 1.0, 0.7,
        "accepted, new best",
    )


# ---------- running_trials ----------


NOW = 10_000_000.0


def make_trial(job_dir: Path, name: str, task: str, n_step_dirs: int | None,
               finished: bool = False, newest_age_s: float = 0.0) -> None:
    """A trial folder. n_step_dirs None = no steps/ folder."""
    trial = job_dir / name
    trial.mkdir(parents=True)
    write_json(trial / "config.json", {"task": {"path": f"/cache/tasks/{task}"}})
    if finished:
        write_json(trial / "result.json", {})
    if n_step_dirs is None:
        return
    for n in range(n_step_dirs):
        step = trial / "steps" / f"step-{n}"
        step.mkdir(parents=True)
        # Older steps are 900 s older than the newest step.
        age = newest_age_s if n == n_step_dirs - 1 else newest_age_s + 900
        os.utime(step, (NOW - age, NOW - age))


@pytest.fixture
def fake_scoring(status, monkeypatch):
    """task.toml of "other_task" is missing; every other task has 3 steps."""

    def load_task_toml(task):
        if Path(task["path"]).name == "other_task":
            raise FileNotFoundError(task["path"])
        return {"n": 3}

    def step_max_points(task_toml):
        return {f"s{k}": 1.0 for k in range(task_toml["n"])}

    for module in (scoring, status):
        monkeypatch.setattr(module, "load_task_toml", load_task_toml, raising=False)
        monkeypatch.setattr(module, "step_max_points", step_max_points, raising=False)


def test_running_trials_reports_unfinished_trials_of_last_job_by_task(
    status, fake_scoring, tmp_path,
):
    """RUN: last job only; finished and step-less trials skipped; step, n_steps, minutes; task order."""
    run = tmp_path / "run"
    old_job = run / "jobs" / "001-aaaaaaaaaa"
    last_job = run / "jobs" / "002-bbbbbbbbbb"
    make_trial(old_job, "t__old", TRAIN[2], n_step_dirs=1)
    make_trial(last_job, "t__b", TRAIN[0], n_step_dirs=2, newest_age_s=150)
    make_trial(last_job, "t__a", "other_task", n_step_dirs=1, newest_age_s=30)
    make_trial(last_job, "t__done", TRAIN[1], n_step_dirs=3, finished=True)
    make_trial(last_job, "t__nosteps", TRAIN[2], n_step_dirs=None)

    trials = status.running_trials(run, NOW)

    assert [(t.job, t.task, t.step, t.n_steps, t.minutes) for t in trials] == [
        ("002-bbbbbbbbbb", TRAIN[0], 2, 3, 2),
        ("002-bbbbbbbbbb", "other_task", 1, None, 0),
    ]


# ---------- render ----------


@pytest.fixture
def rendered(status) -> str:
    Row = status.Row
    rows = [
        Row(iteration=0, candidate="c0", parent=None, train_parent=None,
            train_proposal=None, val_score=0.5, result="starting prompt", comments=""),
        Row(iteration=1, candidate="c1", parent="c0", train_parent=0.5,
            train_proposal=1.0, val_score=0.6, result="accepted, new best",
            comments="crypto-t1 0.50→1.00"),
        Row(iteration=2, candidate=None, parent="c1", train_parent=1.75,
            train_proposal=0.753, val_score=None, result="rejected", comments=""),
        Row(iteration=3, candidate=None, parent="c1", train_parent=None,
            train_proposal=None, val_score=None, result="running", comments=""),
    ]
    running = [
        status.RunningTrial(job="004-c1", task=TRAIN[0], step=2, n_steps=3, minutes=4),
        status.RunningTrial(job="004-c1", task="other_task", step=1, n_steps=None,
                            minutes=0),
    ]
    return status.render(rows, running, 7, 30)


def test_render_prints_trial_count_line_above_header(rendered):
    """RENDER: "Trials: <n> of <max>" line above the table; exact header."""
    lines = [line.strip() for line in rendered.splitlines()]
    assert HEADER in lines
    assert "Trials: 7 of 30" in lines
    assert lines.index("Trials: 7 of 30") < lines.index(HEADER)


def test_render_formats_seed_finished_and_rejected_rows(rendered):
    """RENDER: candidate, train and validation cell formats."""
    cells = table_cells(rendered)
    assert cells[0][:5] == ["0", "`c0`", "—", "0.500", "starting prompt"]
    assert cells[1] == ["1", "`c1`", "0.50 → 1.00", "0.600", "accepted, new best",
                        "crypto-t1 0.50→1.00"]
    assert cells[2][:5] == ["2", "?", "1.75 → 0.75", "—", "rejected"]


def test_render_running_row_lists_parent_and_running_trials(rendered):
    """RENDER: running row candidate, train cell and the running trials in comments."""
    cells = table_cells(rendered)
    assert cells[3] == [
        "3", "(parent `c1`)", "running", "—", "running",
        "crypto-t1 step 2 of 3, 4 min; other_task step 1 of ?, 0 min",
    ]


# ---------- command line ----------


def run_cli(arg: Path) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, "-m", "optimization.gepa_search.status", str(arg)],
        cwd=REPO_ROOT, capture_output=True, text=True, timeout=120,
    )


def test_cli_prints_table_for_run_folder_path_and_exits_0(main_run):
    """CLI: a path to a run folder -> Markdown table on stdout, exit code 0."""
    finished = main_run / "jobs" / "001-aaaaaaaaaa" / "t__done"
    write_json(finished / "result.json", {})
    result = run_cli(main_run)
    assert result.returncode == 0, result.stderr
    assert HEADER in [line.strip() for line in result.stdout.splitlines()]
    assert "of 30" in result.stdout
    assert f"`{candidate_id(SEED)}`" in result.stdout


def test_cli_exits_with_error_when_folder_has_no_settings_json(tmp_path):
    """CLI: no settings.json -> SystemExit (non-zero exit, no traceback)."""
    result = run_cli(tmp_path)
    assert "No module named" not in result.stderr
    assert "Traceback" not in result.stderr
    assert result.returncode != 0
