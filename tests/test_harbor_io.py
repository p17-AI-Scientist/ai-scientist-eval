"""Tests for optimization/harbor_io: trial scores, infrastructure failures, the task split, and the runner state.

Run: uv run --group optimize python -m pytest tests/test_harbor_io.py
"""

import json
from pathlib import Path

import pytest

from optimization.harbor_io import results
from optimization.harbor_io.config import SearchSection, exam_of, pop_search_section, split_tasks
from optimization.harbor_io.runner import HarborRunner, RunnerOptions

# max_points of the steps of the fake task: 3 steps, 10 points in all
MAX_POINTS = {"A": 4.0, "B": 3.0, "C": 3.0}


def write_trial(trial_dir: Path, steps: dict, exception_type: str | None = None) -> Path:
    """result.json with the given verifier "points" (None: no verifier result) for each step."""
    step_results = []
    for name, points in steps.items():
        verifier = None if points is None else {"rewards": {"reward": 0.6667, "points": points}}
        step_results.append({"step_name": name, "verifier_result": verifier})
    result = {
        "config": {"task": {"path": "tasks/dev/exam-hs20-p1"}},
        "step_results": step_results,
        "exception_info": {"exception_type": exception_type} if exception_type else None,
    }
    trial_dir.mkdir(parents=True, exist_ok=True)
    (trial_dir / "result.json").write_text(json.dumps(result))
    return trial_dir


@pytest.fixture
def fake_task(monkeypatch):
    monkeypatch.setattr(results, "step_max_points", lambda task: dict(MAX_POINTS))


# ---------- read_trial ----------


def test_read_trial_divides_points_by_step_count(tmp_path, fake_task):
    # The verifier writes exam points x 3 steps: A 4 of 4, B 2 of 3, C 0 of 3.
    trial = write_trial(tmp_path / "t", {"A": 12.0, "B": 6.0, "C": 0.0})
    score, info = results.read_trial(trial, with_messages=False, max_chars=100)
    assert score == pytest.approx(6 / 10)
    assert [s["points"] for s in info["steps"]] == pytest.approx([4.0, 2.0, 0.0])
    assert info["score"] == score


def test_read_trial_missing_step_counts_0_and_uses_task_step_count(tmp_path, fake_task):
    # Only A ran; its points are still scaled by the 3 steps of the task.
    trial = write_trial(tmp_path / "t", {"A": 12.0})
    score, _ = results.read_trial(trial, with_messages=False, max_chars=100)
    assert score == pytest.approx(4 / 10)


def test_read_trial_full_points_give_1(tmp_path, fake_task):
    trial = write_trial(tmp_path / "t", {"A": 12.0, "B": 9.0, "C": 9.0})
    assert results.read_trial(trial, with_messages=False, max_chars=100)[0] == pytest.approx(1.0)


def write_answer(trial_dir: Path, step: str) -> None:
    answers = trial_dir / "steps" / step / "artifacts" / "app" / "answers"
    answers.mkdir(parents=True, exist_ok=True)
    (answers / f"{step}.md").write_text("answer")


def test_read_trial_gives_the_failure_type_of_each_step(tmp_path, fake_task):
    """TRIAL_FAIL_01: failure is None for full points, "no_answer_file" for a step without a file in
    /app/answers, "lost_points" for a step with a file and less than full points."""
    trial = write_trial(tmp_path / "t", {"A": 12.0, "B": 3.0, "C": 0.0})
    for step in ("A", "B"):
        write_answer(trial, step)
    _, info = results.read_trial(trial, with_messages=False, max_chars=100)
    assert {s["step"]: s["failure"] for s in info["steps"]} == {
        "A": None, "B": "lost_points", "C": "no_answer_file"}


def test_read_trial_failure_is_agent_error_for_a_step_with_an_exception(tmp_path, fake_task):
    """TRIAL_FAIL_02: a step with exception_info -> failure "agent_error", even with an answer file."""
    trial = write_trial(tmp_path / "t", {"A": 0.0})
    result = json.loads((trial / "result.json").read_text())
    result["step_results"][0]["exception_info"] = {"exception_type": "NonZeroAgentExitCodeError"}
    (trial / "result.json").write_text(json.dumps(result))
    write_answer(trial, "A")
    _, info = results.read_trial(trial, with_messages=False, max_chars=100)
    assert info["steps"][0]["failure"] == "agent_error"
    assert info["steps"][0]["error"] == "NonZeroAgentExitCodeError"


def test_read_trial_failure_is_not_graded_for_a_step_without_verifier_result(tmp_path, fake_task):
    """TRIAL_FAIL_03: a step with no verifier result -> failure "not_graded"."""
    trial = write_trial(tmp_path / "t", {"A": None})
    write_answer(trial, "A")
    _, info = results.read_trial(trial, with_messages=False, max_chars=100)
    assert info["steps"][0]["failure"] == "not_graded"


# ---------- infra_failure ----------


def test_infra_failure_none_when_every_step_is_graded(tmp_path, fake_task):
    trial = write_trial(tmp_path / "t", {"A": 0.0, "B": 0.0, "C": 0.0})
    assert results.infra_failure(trial) is None


def test_infra_failure_for_trial_cut_after_some_steps(tmp_path, fake_task):
    trial = write_trial(tmp_path / "t", {"A": 12.0, "B": 6.0, "C": None}, exception_type="CancelledError")
    assert results.infra_failure(trial) == "CancelledError"


def test_infra_failure_for_missing_step_without_exception(tmp_path, fake_task):
    trial = write_trial(tmp_path / "t", {"A": 12.0, "B": 6.0})
    assert results.infra_failure(trial) == "MissingSteps"


def test_infra_failure_uses_step_exception(tmp_path, fake_task):
    trial = write_trial(tmp_path / "t", {"A": 12.0, "B": 6.0, "C": None})
    result = json.loads((trial / "result.json").read_text())
    result["step_results"][2]["exception_info"] = {"exception_type": "RewardFileNotFoundError"}
    (trial / "result.json").write_text(json.dumps(result))
    assert results.infra_failure(trial) == "RewardFileNotFoundError"


def test_infra_failure_without_result(tmp_path):
    assert results.infra_failure(tmp_path) == "NoTrialResult"


# ---------- step_max_points ----------


def local_task(tmp_path: Path, toml: str):
    from harbor.models.trial.config import TaskConfig

    task_dir = tmp_path / "exam-hs20-p1"
    task_dir.mkdir()
    (task_dir / "task.toml").write_text(toml)
    return TaskConfig(path=task_dir)


def test_step_max_points_in_task_toml_order(tmp_path):
    task = local_task(tmp_path, '[[metadata.steps]]\nname = "B"\nmax_points = 3\n[[metadata.steps]]\nname = "A"\nmax_points = 4.5\n')
    assert list(results.step_max_points(task).items()) == [("B", 3.0), ("A", 4.5)]


def test_step_max_points_names_step_without_max_points(tmp_path):
    task = local_task(tmp_path, '[[metadata.steps]]\nname = "A"\nmax_points = 4\n[[metadata.steps]]\nname = "B"\n')
    with pytest.raises(ValueError, match=r"\['B'\]"):
        results.step_max_points(task)


def test_step_max_points_without_steps(tmp_path):
    with pytest.raises(ValueError, match="no \\[\\[metadata.steps"):
        results.step_max_points(local_task(tmp_path, "[metadata]\nmax_points = 4\n"))


# ---------- split_tasks ----------


def test_exam_of():
    assert exam_of("network_security-hs14-p10") == "network_security-hs14"
    assert exam_of("applied_cryptography-fs20-p4") == "applied_cryptography-fs20"


def test_split_puts_every_third_exam_into_validation():
    names = [f"{exam}-p{i}" for exam in ("a-fs20", "b-hs21", "c-fs20", "d-hs20", "e-fs12", "f-hs22") for i in (1, 2, 10)]
    train, val = split_tasks(names, None)
    assert {exam_of(n) for n in val} == {"c-fs20", "f-hs22"}
    assert not {exam_of(n) for n in train} & {exam_of(n) for n in val}
    assert sorted(train + val) == sorted(names)


def test_split_with_fewer_than_3_exams_has_no_validation():
    assert split_tasks(["a-fs20-p1", "b-fs20-p1", "b-fs20-p2"], None) == (["a-fs20-p1", "b-fs20-p1", "b-fs20-p2"], [])


def test_split_with_given_validation_tasks():
    assert split_tasks(["a-p1", "a-p2", "b-p1"], ["a-p2"]) == (["a-p1", "b-p1"], ["a-p2"])


def test_split_leaves_out_excluded_tasks_from_train():
    """SPLIT_EXCL_01: excluded tasks are in neither set."""
    assert split_tasks(["a-p1", "a-p2", "b-p1"], ["a-p2"], ["b-p1"]) == (["a-p1"], ["a-p2"])


def test_split_default_validation_ignores_excluded_tasks():
    """SPLIT_EXCL_02: the default split (every third exam) is made after the exclusion."""
    names = ["a-fs20-p1", "b-fs20-p1", "c-fs20-p1", "c-fs20-p2"]
    assert split_tasks(names, None, ["c-fs20-p2"]) == (["a-fs20-p1", "b-fs20-p1"], ["c-fs20-p1"])


def test_split_exits_for_unknown_excluded_task():
    """SPLIT_EXCL_03: an excluded name that is not a task -> SystemExit naming it."""
    with pytest.raises(SystemExit, match="x-p9"):
        split_tasks(["a-p1", "b-p1"], ["a-p1"], ["x-p9"])


def test_split_exits_for_task_that_is_validation_and_excluded():
    """SPLIT_EXCL_04: a task in both val_names and exclude -> SystemExit naming it."""
    with pytest.raises(SystemExit, match="a-p1"):
        split_tasks(["a-p1", "b-p1"], ["a-p1"], ["a-p1"])


# ---------- pop_search_section ----------
# SECTION_NN: the `gepa` section of a search config (SearchSection, pop_search_section).


def test_pop_search_section_returns_all_fields_and_removes_section():
    """SECTION_01: val_tasks (new list, given order), seed (Path, relative stays relative), run_name;
    the `gepa` key is removed and the other keys are unchanged."""
    tasks = ["b-fs20-p2", "a-fs20-p1"]
    config = {"jobs_dir": "jobs", "gepa": {"val_tasks": tasks, "seed": "seeds/s.md.j2", "run_name": "r1"}}
    result = pop_search_section(config)
    assert result == SearchSection(val_tasks=["b-fs20-p2", "a-fs20-p1"], seed=Path("seeds/s.md.j2"), run_name="r1")
    assert result.val_tasks is not tasks
    assert not result.seed.is_absolute()
    assert config == {"jobs_dir": "jobs"}


def test_pop_search_section_with_only_val_tasks_gives_none_for_other_fields():
    """SECTION_02: a section with val_tasks only (the old config shape) -> seed and run_name None."""
    assert pop_search_section({"gepa": {"val_tasks": ["a-p1"]}}) == SearchSection(val_tasks=["a-p1"])


def test_pop_search_section_without_section_returns_empty_section():
    """SECTION_03: no section -> SearchSection() with all fields None; config unchanged."""
    config = {"jobs_dir": "jobs"}
    assert pop_search_section(config) == SearchSection(val_tasks=None, seed=None, run_name=None)
    assert config == {"jobs_dir": "jobs"}


@pytest.mark.parametrize(
    "section",
    [None, {}, {"val_tasks": None, "seed": None, "run_name": None}],
    ids=["null-section", "empty-mapping", "null-values"],
)
def test_pop_search_section_with_empty_section_returns_empty_section(section):
    """SECTION_04: null section, empty mapping, or null values -> SearchSection(); section removed."""
    config = {"jobs_dir": "jobs", "gepa": section}
    assert pop_search_section(config) == SearchSection()
    assert config == {"jobs_dir": "jobs"}


@pytest.mark.parametrize("section", [["a-p1"], "a-p1"])
def test_pop_search_section_rejects_section_that_is_not_a_mapping(section):
    """SECTION_05: section is not a mapping -> SystemExit naming `gepa`."""
    with pytest.raises(SystemExit, match="gepa"):
        pop_search_section({"gepa": section})


def test_pop_search_section_rejects_unknown_key():
    """SECTION_06: a key other than val_tasks, seed, run_name -> SystemExit naming `gepa` and the key."""
    with pytest.raises(SystemExit, match="gepa") as error:
        pop_search_section({"gepa": {"val_tasks": ["a-p1"], "model": "m1"}})
    assert "model" in str(error.value)


@pytest.mark.parametrize("val_tasks", ["a-p1,b-p1", ["a-p1", 3], [], [""]])
def test_pop_search_section_rejects_val_tasks_that_are_not_non_empty_strings(val_tasks):
    """SECTION_07: val_tasks is not a non-empty list of non-empty strings -> SystemExit naming `gepa`."""
    with pytest.raises(SystemExit, match="gepa"):
        pop_search_section({"gepa": {"val_tasks": val_tasks}})


def test_pop_search_section_returns_exclude_tasks():
    """SECTION_10: exclude_tasks -> a new list in the given order."""
    tasks = ["b-p1", "a-p1"]
    result = pop_search_section({"gepa": {"exclude_tasks": tasks}})
    assert result == SearchSection(exclude_tasks=["b-p1", "a-p1"])
    assert result.exclude_tasks is not tasks


@pytest.mark.parametrize("exclude_tasks", ["a-p1", ["a-p1", 3], [], [""]])
def test_pop_search_section_rejects_exclude_tasks_that_are_not_non_empty_strings(exclude_tasks):
    """SECTION_11: exclude_tasks is not a non-empty list of non-empty strings -> SystemExit naming `gepa`."""
    with pytest.raises(SystemExit, match="gepa"):
        pop_search_section({"gepa": {"exclude_tasks": exclude_tasks}})


def test_pop_search_section_returns_reflection_model():
    """SECTION_12: reflection_model -> the string as given; other fields None."""
    result = pop_search_section({"gepa": {"reflection_model": "qwen/qwen3.5-397b-a17b"}})
    assert result == SearchSection(reflection_model="qwen/qwen3.5-397b-a17b")


@pytest.mark.parametrize("model", ["", 3, ["m"]], ids=["empty", "number", "list"])
def test_pop_search_section_rejects_reflection_model_that_is_not_a_non_empty_string(model):
    """SECTION_13: reflection_model is not a non-empty string -> SystemExit naming `gepa`."""
    with pytest.raises(SystemExit, match="gepa"):
        pop_search_section({"gepa": {"reflection_model": model}})


@pytest.mark.parametrize("seed", ["", 3, ["s.md.j2"]], ids=["empty", "number", "list"])
def test_pop_search_section_rejects_seed_that_is_not_a_non_empty_string(seed):
    """SECTION_08: seed is not a non-empty string -> SystemExit naming `gepa`."""
    with pytest.raises(SystemExit, match="gepa"):
        pop_search_section({"gepa": {"seed": seed}})


@pytest.mark.parametrize("run_name", ["", 3, "runs/r1"], ids=["empty", "number", "slash"])
def test_pop_search_section_rejects_run_name_that_is_not_a_plain_non_empty_string(run_name):
    """SECTION_09: run_name is not a non-empty string or contains "/" -> SystemExit naming `gepa`."""
    with pytest.raises(SystemExit, match="gepa"):
        pop_search_section({"gepa": {"run_name": run_name}})


# ---------- HarborRunner state ----------


class StubTarget:
    """A runner.Target that puts the candidate path into the agent kwargs."""

    kind = "stub"

    def write(self, out_dir, cid, text):
        return out_dir / cid

    def check(self, text, path):
        return None

    def apply(self, agent, path):
        agent["kwargs"] = {"candidate": str(path)}


def test_runner_starts_empty(tmp_path):
    runner = HarborRunner({}, tmp_path, RunnerOptions(), StubTarget())
    assert (runner.history, runner._n_jobs) == ([], 0)


def test_runner_continues_history_and_job_numbers(tmp_path):
    (tmp_path / "history.json").write_text(json.dumps([{"candidate": "c", "job": "002-c", "task": "t", "score": 0.5}]))
    for name in ("001-aaaa", "002-bbbb", "002-bbbb-retry1"):
        (tmp_path / "jobs" / name).mkdir(parents=True)
    runner = HarborRunner({}, tmp_path, RunnerOptions(), StubTarget())
    assert len(runner.history) == 1
    assert runner._n_jobs == 2


def test_job_config_is_quiet(tmp_path):
    base = {"agents": [{"name": "a", "model_name": "m"}], "datasets": [{"path": "tasks"}]}
    runner = HarborRunner(base, tmp_path, RunnerOptions(), StubTarget())
    seed = tmp_path / "seed.md.j2"
    seed.write_text("x {{ instruction }}")
    assert runner._job_config("001-x", seed, ["t1"]).quiet is True
