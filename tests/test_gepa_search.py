"""Black-box tests for the optimization.gepa_search package.

Run: uv run --group optimize pytest tests/test_gepa_search.py -q

Each test names the specification item it checks:
- OPT: options.py
- EVAL: evaluator.py (HarborEvaluator)
- SEARCH: search.py (read_seed, parse_val_tasks, default_run_name,
  require_api_key, build_settings, write_outputs, reject_eval_configs,
  EVAL_CONFIG_DIR)
- PROMPT / SKILL: build_spec and the typer command of prompt.py / skill.py
"""

import json
from datetime import datetime
from pathlib import Path
from types import SimpleNamespace

import pytest
import typer
from typer.testing import CliRunner

from optimization.gepa_search import prompt, skill
from optimization.gepa_search.core import options, search
from optimization.gepa_search.core.evaluator import HarborEvaluator
from optimization.gepa_search.core.options import Feedback
from optimization.gepa_search.core.search import SearchOptions, SearchSpec
from optimization.gepa_search.prompt import PromptTarget
from optimization.gepa_search.skill import SkillTarget
from optimization.harbor_io.runner import candidate_id

VALID_PROMPT = "Answer with care.\n\n{{ instruction }}\n"


# ---------- fixtures and fakes ----------


@pytest.fixture
def seed_file(tmp_path: Path) -> Path:
    path = tmp_path / "seed.md.j2"
    path.write_text(VALID_PROMPT)
    return path


@pytest.fixture
def skill_dir(tmp_path: Path) -> Path:
    folder = tmp_path / "my-skill"
    folder.mkdir()
    (folder / "SKILL.md").write_text("---\nname: my-skill\ndescription: x\n---\nbody\n")
    return folder


class FakeRunner:
    """Records each run() call. The score of a task is len(text) + index of task name."""

    def __init__(self, fail: Exception | None = None):
        self.calls: list[tuple[str, list[str]]] = []
        self.fail = fail

    def run(self, text: str, tasks: list[str]) -> dict[str, tuple[float, dict]]:
        self.calls.append((text, list(tasks)))
        if self.fail:
            raise self.fail
        return {t: (float(len(text)), {"text": text, "task": t}) for t in tasks}


def make_options(**changes) -> SearchOptions:
    values = dict(
        configs=["configs/a.yaml"],
        run_name=None,
        val_tasks=None,
        max_evals=options.DEFAULT_MAX_EVALS,
        minibatch=options.DEFAULT_MINIBATCH,
        reflection_model=options.DEFAULT_REFLECTION_MODEL,
        feedback=Feedback.TRAJECTORY,
        feedback_chars=options.DEFAULT_FEEDBACK_CHARS,
        dry_run=False,
    )
    values.update(changes)
    return SearchOptions(**values)


# ---------- options.py ----------


def test_options_constants_and_feedback_values_match_spec():
    """OPT_01: default constants and Feedback string values."""
    assert (options.DEFAULT_MAX_EVALS, options.DEFAULT_MINIBATCH) == (150, 5)
    assert (options.DEFAULT_FEEDBACK_CHARS, options.DEFAULT_MAX_PROMPT_CHARS) == (2000, 4000)
    assert options.DEFAULT_REFLECTION_MODEL == "RCP-AIaaS/Qwen/Qwen3.5-397B-A17B"
    assert Feedback("trajectory") is Feedback.TRAJECTORY
    assert Feedback("scores") is Feedback.SCORES
    assert Feedback.SCORES == "scores"  # str Enum


# ---------- evaluator.py ----------


def test_evaluator_returns_empty_list_without_runner_calls_for_empty_pairs():
    """EVAL_01: empty pairs -> [] and zero runner calls."""
    runner = FakeRunner()
    assert HarborEvaluator(runner)([]) == []
    assert runner.calls == []


def test_evaluator_runs_each_candidate_once_and_keeps_pair_order():
    """EVAL_02: one call per distinct candidate, tasks in first-appearance order
    with duplicates kept; outcomes in the order of pairs."""
    runner = FakeRunner()
    pairs = [("A", "t1"), ("BB", "t2"), ("A", "t3"), ("A", "t1")]
    result = HarborEvaluator(runner)(pairs)

    assert sorted(runner.calls) == [("A", ["t1", "t3", "t1"]), ("BB", ["t2"])]
    assert result == [
        (1.0, {"text": "A", "task": "t1"}),
        (2.0, {"text": "BB", "task": "t2"}),
        (1.0, {"text": "A", "task": "t3"}),
        (1.0, {"text": "A", "task": "t1"}),
    ]


def test_evaluator_propagates_runner_exception():
    """EVAL_03: an exception from runner.run reaches the caller."""
    with pytest.raises(RuntimeError, match="harbor down"):
        HarborEvaluator(FakeRunner(fail=RuntimeError("harbor down")))([("A", "t1")])


# ---------- search.py ----------


def test_read_seed_returns_text_of_valid_seed(seed_file: Path):
    """SEARCH_01: valid seed -> file text."""
    assert search.read_seed(PromptTarget(max_chars=4000), seed_file) == VALID_PROMPT


def test_read_seed_exits_with_path_and_check_error_for_invalid_seed(tmp_path: Path):
    """SEARCH_02: invalid seed (no {{ instruction }}) -> SystemExit with path and error."""
    bad = tmp_path / "bad.md.j2"
    bad.write_text("no placeholder")
    target = PromptTarget(max_chars=4000)
    error = target.check("no placeholder", bad)
    with pytest.raises(SystemExit) as info:
        search.read_seed(target, bad)
    message = str(info.value)
    assert str(bad) in message
    assert error in message


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        (None, None),  # missing
        ("", None),  # empty string boundary
        ("a", ["a"]),  # single item
        ("a,b", ["a", "b"]),  # nominal
        ("a, ,b,", ["a", "b"]),  # blank and trailing items dropped
        ("  a  ,\tb ", ["a", "b"]),  # whitespace stripped
    ],
)
def test_parse_val_tasks_maps_value_to_task_list(value, expected):
    """SEARCH_03: parse_val_tasks partitions."""
    assert search.parse_val_tasks(value) == expected


def test_default_run_name_uses_zero_padded_timestamp():
    """SEARCH_04: "gepa-" + %Y-%m-%d__%H-%M-%S (single-digit fields padded)."""
    now = datetime(2026, 1, 2, 3, 4, 5)
    assert search.default_run_name(now) == "gepa-2026-01-02__03-04-05"


def test_require_api_key_returns_value_of_named_variable():
    """SEARCH_05: present key -> value."""
    agent = {"model_api_key_name": "MY_KEY"}
    assert search.require_api_key(agent, {"MY_KEY": "secret"}) == "secret"


@pytest.mark.parametrize("environ", [{}, {"MY_KEY": ""}], ids=["missing", "empty"])
def test_require_api_key_exits_naming_variable_when_missing_or_empty(environ):
    """SEARCH_06: missing or empty key -> SystemExit naming the variable."""
    with pytest.raises(SystemExit) as info:
        search.require_api_key({"model_api_key_name": "MY_KEY"}, environ)
    assert "MY_KEY" in str(info.value)


SETTINGS_KEYS = {
    "optimizer", "configs", "target", "skill", "skills", "prompt_template", "seed",
    "agent", "model", "reflection_model", "train", "val", "max_evals", "minibatch", "proposals", "feedback",
    "score_version",
}


def test_build_settings_for_skill_spec_with_full_agent(skill_dir: Path):
    """SEARCH_07: all keys, values from spec/options/agent, JSON-serializable."""
    spec = SearchSpec(
        target=SkillTarget(skill_dir, max_chars=4000), seed_path=skill_dir / "SKILL.md",
        objective="o", background="b", best_file="best_SKILL.md", skill_dir=skill_dir,
    )
    opts = make_options(configs=["c1.yaml", "c2.yaml"], max_evals=7, minibatch=2,
                        reflection_model="r-model", feedback=Feedback.SCORES)
    agent = {"name": "terminus-2", "import_path": "pkg:Agent", "model_name": "m1",
             "skills": ["/s/one"], "kwargs": {"prompt_template_path": "/p.j2"}}

    settings = search.build_settings(spec, opts, agent, ["t1", "t2"], ["v1"])

    assert set(settings) == SETTINGS_KEYS
    assert settings == {
        "optimizer": "gepa.optimize_anything", "configs": ["c1.yaml", "c2.yaml"],
        "target": "skill", "skill": str(skill_dir), "skills": ["/s/one"],
        "prompt_template": "/p.j2", "seed": str(skill_dir / "SKILL.md"),
        "agent": "terminus-2", "model": "m1", "reflection_model": "r-model",
        "train": ["t1", "t2"], "val": ["v1"], "max_evals": 7, "minibatch": 2,
        "proposals": [1, 1], "feedback": "scores", "score_version": search.SCORE_VERSION,
    }
    assert json.loads(json.dumps(settings)) == settings


def test_build_settings_for_prompt_spec_with_minimal_agent(seed_file: Path):
    """SEARCH_08: absent agent fields -> None / [] / import_path fallback; kwargs None allowed."""
    spec = SearchSpec(target=PromptTarget(max_chars=4000), seed_path=seed_file,
                      objective="o", background="b", best_file="best_prompt.md.j2")
    agent = {"import_path": "pkg:Agent", "kwargs": None, "skills": None}

    settings = search.build_settings(spec, make_options(), agent, [], [])

    assert set(settings) == SETTINGS_KEYS
    assert settings["target"] == "prompt"
    assert settings["skill"] is None
    assert settings["skills"] == []
    assert settings["prompt_template"] is None
    assert settings["agent"] == "pkg:Agent"
    assert settings["model"] is None
    assert settings["feedback"] == "trajectory"
    assert (settings["train"], settings["val"]) == ([], [])
    json.dumps(settings)


def test_write_outputs_writes_summary_and_best_file(tmp_path: Path):
    """SEARCH_09: summary.json in candidate order and best file with best text."""
    result = SimpleNamespace(
        candidates=[{"current_candidate": "seed text"}, {"current_candidate": "better text"}],
        val_aggregate_scores=[0.25, 0.75],
        best_candidate="better text",
        best_idx=1,
    )
    best_path = search.write_outputs(tmp_path, result, "best_prompt.md.j2")

    assert best_path == tmp_path / "best_prompt.md.j2"
    assert best_path.read_text() == "better text"
    summary = json.loads((tmp_path / "summary.json").read_text())
    assert summary == {
        "best": candidate_id("better text"),
        "candidates": [
            {"id": candidate_id("seed text"), "val_score": 0.25},
            {"id": candidate_id("better text"), "val_score": 0.75},
        ],
    }


def test_eval_config_dir_is_absolute_top_level_configs_folder():
    """SEARCH_10: EVAL_CONFIG_DIR is absolute, named "configs", parent holds pyproject.toml."""
    assert isinstance(search.EVAL_CONFIG_DIR, Path)
    assert search.EVAL_CONFIG_DIR.is_absolute()
    assert search.EVAL_CONFIG_DIR.name == "configs"
    assert (search.EVAL_CONFIG_DIR.parent / "pyproject.toml").is_file()


@pytest.fixture
def eval_dir(tmp_path: Path) -> Path:
    folder = tmp_path / "configs"
    (folder / "prompts").mkdir(parents=True)
    return folder


@pytest.mark.parametrize(
    "path",
    ["configs/C_train.yaml", "configs/prompts/x.yaml", "configs"],
    ids=["file-in-folder", "file-in-subfolder", "folder-itself"],
)
def test_reject_eval_configs_exits_naming_path_inside_eval_dir(path, eval_dir, tmp_path):
    """SEARCH_11: absolute path inside eval_dir (folder, file, descendant) -> SystemExit
    naming the path and optimization/configs/."""
    bad = str(tmp_path / path)
    with pytest.raises(SystemExit) as info:
        search.reject_eval_configs([bad], eval_dir)
    message = str(info.value)
    assert bad in message
    assert "optimization/configs/" in message


def test_reject_eval_configs_exits_for_relative_path_resolving_into_eval_dir(
        eval_dir, tmp_path, monkeypatch):
    """SEARCH_12: relative path resolved from the working folder into eval_dir -> SystemExit."""
    monkeypatch.chdir(tmp_path / "configs" / "prompts")
    with pytest.raises(SystemExit) as info:
        search.reject_eval_configs(["../C_train.yaml"], eval_dir)
    message = str(info.value)
    resolved = str((tmp_path / "configs" / "C_train.yaml").resolve())
    assert "../C_train.yaml" in message or resolved in message


@pytest.mark.parametrize(
    "paths",
    [[], ["configs_extra/x.yaml"], ["other/configs/x.yaml", "y.yaml"]],
    ids=["empty-list", "sibling-with-same-prefix", "outside-paths"],
)
def test_reject_eval_configs_returns_none_for_paths_outside_eval_dir(
        paths, eval_dir, tmp_path, monkeypatch):
    """SEARCH_13: no path inside eval_dir (empty list, prefix-sharing sibling) -> None."""
    monkeypatch.chdir(tmp_path)
    assert search.reject_eval_configs(paths, eval_dir) is None


def test_reject_eval_configs_exits_for_one_bad_path_in_mixed_list(eval_dir, tmp_path):
    """SEARCH_14: mixed list, one path inside eval_dir -> SystemExit naming that path."""
    good = str(tmp_path / "optimization" / "configs" / "gepa_prompt_qwen.yaml")
    bad = str(eval_dir / "C_train.yaml")
    with pytest.raises(SystemExit) as info:
        search.reject_eval_configs([good, bad], eval_dir)
    assert bad in str(info.value)


def test_search_options_has_no_model_field():
    """SEARCH_15: SearchOptions no longer accepts a model field."""
    with pytest.raises(TypeError):
        make_options(model="m1")


# ---------- prompt.py / skill.py build_spec ----------


def test_prompt_build_spec_returns_prompt_target_spec(seed_file: Path):
    """PROMPT_01: PromptTarget, seed path, best file name, no skill, background holds placeholder."""
    spec = prompt.build_spec(seed_file, 1234)
    assert isinstance(spec.target, PromptTarget)
    assert spec.target.kind == "prompt"
    assert spec.target.max_chars == 1234
    assert spec.seed_path == seed_file
    assert spec.best_file == "best_prompt.md.j2"
    assert spec.skill_dir is None
    assert spec.objective.strip()
    assert "{{ instruction }}" in spec.background


def test_skill_build_spec_defaults_seed_to_skill_md(skill_dir: Path):
    """SKILL_01: no seed -> skill/SKILL.md; SkillTarget; best_SKILL.md; skill_dir set."""
    spec = skill.build_spec(skill_dir, None, 1234)
    assert isinstance(spec.target, SkillTarget)
    assert spec.target.kind == "skill"
    assert spec.target.max_chars == 1234
    assert spec.seed_path == skill_dir / "SKILL.md"
    assert spec.best_file == "best_SKILL.md"
    assert spec.skill_dir == skill_dir
    assert spec.objective.strip() and spec.background.strip()


def test_skill_build_spec_uses_given_seed(skill_dir: Path, tmp_path: Path):
    """SKILL_02: explicit seed path is kept."""
    seed = tmp_path / "other_SKILL.md"
    seed.write_text((skill_dir / "SKILL.md").read_text())
    assert skill.build_spec(skill_dir, seed, 4000).seed_path == seed


def test_skill_build_spec_exits_for_folder_without_skill_md(tmp_path: Path):
    """SKILL_03: folder without SKILL.md -> SystemExit."""
    empty = tmp_path / "empty-skill"
    empty.mkdir()
    with pytest.raises(SystemExit):
        skill.build_spec(empty, None, 4000)


# ---------- CLI argument handling ----------


def _app(main) -> typer.Typer:
    app = typer.Typer()
    app.command()(main)
    return app


@pytest.fixture
def captured(monkeypatch) -> list[tuple[SearchSpec, SearchOptions]]:
    calls: list = []
    record = lambda spec, opts: calls.append((spec, opts))  # noqa: E731
    monkeypatch.setattr(prompt, "run_search", record)
    monkeypatch.setattr(skill, "run_search", record)
    return calls


@pytest.mark.parametrize(
    ("module", "args"),
    [
        ("prompt", ["-c", "a.yaml"]),  # missing --seed
        ("prompt", ["--seed", "SEED"]),  # missing --config
        ("skill", ["-c", "a.yaml"]),  # missing --skill
        ("prompt", ["--seed", "SEED", "-c", "a.yaml", "--feedback", "bogus"]),
        ("skill", ["--skill", "SKILL", "-c", "a.yaml", "--feedback", "bogus"]),
        ("prompt", ["--seed", "SEED", "-c", "a.yaml", "--skill", "SKILL"]),  # no --skill on prompt
        ("prompt", ["--seed", "SEED", "-c", "a.yaml", "--model", "x"]),  # --model removed
        ("skill", ["--skill", "SKILL", "-c", "a.yaml", "--model", "x"]),  # --model removed
    ],
    ids=["prompt-no-seed", "prompt-no-config", "skill-no-skill", "prompt-bad-feedback",
         "skill-bad-feedback", "prompt-rejects-skill", "prompt-rejects-model",
         "skill-rejects-model"],
)
def test_cli_exits_with_usage_error(module, args, seed_file, skill_dir, captured):
    """CLI_01: invalid arguments -> exit code 2 and run_search is not called."""
    args = [str(seed_file) if a == "SEED" else str(skill_dir) if a == "SKILL" else a for a in args]
    main = {"prompt": prompt.main, "skill": skill.main}[module]
    result = CliRunner().invoke(_app(main), args)
    assert result.exit_code == 2, result.output
    assert captured == []


def test_prompt_cli_maps_defaults_into_search_options(seed_file: Path, captured):
    """CLI_02: only required options -> spec from build_spec and default SearchOptions."""
    result = CliRunner().invoke(_app(prompt.main), ["--seed", str(seed_file), "-c", "a.yaml"])
    assert result.exit_code == 0, result.output
    [(spec, opts)] = captured
    assert spec.seed_path == seed_file
    assert spec.target.kind == "prompt"
    assert opts == make_options(configs=["a.yaml"])


def test_prompt_cli_maps_explicit_options(seed_file: Path, captured):
    """CLI_03: repeated -c, parsed --val-tasks, enum --feedback, numbers, flags."""
    args = [
        "--seed", str(seed_file), "-c", "a.yaml", "--config", "b.yaml",
        "--run-name", "r1", "--val-tasks", "x, y,",
        "--max-evals", "1", "--minibatch", "1", "--reflection-model", "rm",
        "--feedback", "scores", "--feedback-chars", "0", "--max-prompt-chars", "100",
        "--dry-run",
    ]
    result = CliRunner().invoke(_app(prompt.main), args)
    assert result.exit_code == 0, result.output
    [(spec, opts)] = captured
    assert opts == make_options(
        configs=["a.yaml", "b.yaml"], run_name="r1", val_tasks=["x", "y"],
        max_evals=1, minibatch=1, reflection_model="rm", feedback=Feedback.SCORES,
        feedback_chars=0, dry_run=True,
    )
    assert spec.target.max_chars == 100


def test_skill_cli_maps_skill_and_defaults(skill_dir: Path, captured):
    """CLI_04: --skill without --seed -> skill spec with SKILL.md seed and default options."""
    result = CliRunner().invoke(_app(skill.main), ["--skill", str(skill_dir), "-c", "a.yaml"])
    assert result.exit_code == 0, result.output
    [(spec, opts)] = captured
    assert spec.skill_dir == skill_dir
    assert spec.seed_path == skill_dir / "SKILL.md"
    assert opts == make_options(configs=["a.yaml"])


# ---------- budget and resume ----------


@pytest.mark.parametrize(
    "max_evals, minibatch, n_val, expected",
    [
        (150, 5, 8, (7, 14)),  # the defaults with 8 validation tasks
        (30, 3, 8, (1, 3)),  # the old defaults
        (8, 3, 8, (0, 0)),  # the seed takes the whole budget
        (5, 3, 8, (0, 0)),
        (14, 3, 8, (0, 1)),  # one proposal only if the child is not better
    ],
)
def test_proposal_range(max_evals, minibatch, n_val, expected):
    assert search.proposal_range(max_evals, minibatch, n_val) == expected


SETTINGS = {"max_evals": 150, "score_version": search.SCORE_VERSION}
NOW = datetime(2026, 12, 10, 9, 5, 7)


def test_prepare_out_dir_new_run_writes_settings(tmp_path, monkeypatch):
    monkeypatch.setattr(search, "OUTPUT_ROOT", tmp_path)
    out_dir = search.prepare_out_dir(make_options(run_name="r1"), SETTINGS, NOW)
    assert out_dir == tmp_path / "r1"
    assert json.loads((out_dir / "settings.json").read_text()) == SETTINGS


def test_prepare_out_dir_new_run_default_name(tmp_path, monkeypatch):
    monkeypatch.setattr(search, "OUTPUT_ROOT", tmp_path)
    assert search.prepare_out_dir(make_options(), SETTINGS, NOW) == tmp_path / "gepa-2026-12-10__09-05-07"


def test_prepare_out_dir_existing_folder_without_resume_exits(tmp_path, monkeypatch):
    monkeypatch.setattr(search, "OUTPUT_ROOT", tmp_path)
    (tmp_path / "r1").mkdir()
    with pytest.raises(SystemExit, match="--resume"):
        search.prepare_out_dir(make_options(run_name="r1"), SETTINGS, NOW)


def test_prepare_out_dir_resume_with_same_settings_keeps_folder(tmp_path, monkeypatch):
    monkeypatch.setattr(search, "OUTPUT_ROOT", tmp_path)
    search.prepare_out_dir(make_options(run_name="r1"), SETTINGS, NOW)
    (tmp_path / "r1" / "history.json").write_text("[]")
    assert search.prepare_out_dir(make_options(run_name="r1", resume=True), SETTINGS, NOW) == tmp_path / "r1"
    assert (tmp_path / "r1" / "history.json").read_text() == "[]"


def test_prepare_out_dir_resume_refuses_other_settings(tmp_path, monkeypatch):
    monkeypatch.setattr(search, "OUTPUT_ROOT", tmp_path)
    (tmp_path / "old").mkdir()
    # a run from before the score fix has no score_version
    (tmp_path / "old" / "settings.json").write_text(json.dumps({"max_evals": 150}))
    with pytest.raises(SystemExit, match="score_version"):
        search.prepare_out_dir(make_options(run_name="old", resume=True), SETTINGS, NOW)


@pytest.mark.parametrize("run_name, message", [(None, "--run-name"), ("missing", "Nothing to resume")])
def test_prepare_out_dir_resume_exits_without_run(tmp_path, monkeypatch, run_name, message):
    monkeypatch.setattr(search, "OUTPUT_ROOT", tmp_path)
    with pytest.raises(SystemExit, match=message):
        search.prepare_out_dir(make_options(run_name=run_name, resume=True), SETTINGS, NOW)


def test_cli_maps_resume(seed_file: Path, captured):
    result = CliRunner().invoke(
        _app(prompt.main), ["--seed", str(seed_file), "-c", "a.yaml", "--run-name", "r1", "--resume"]
    )
    assert result.exit_code == 0, result.output
    [(_, opts)] = captured
    assert opts == make_options(configs=["a.yaml"], run_name="r1", resume=True)


# ---------- BestCandidateLog ----------


def _valset_event(text: str, best: bool) -> dict:
    return {"iteration": 3, "candidate": {"current_candidate": text}, "average_score": 0.5,
            "num_examples_evaluated": 7, "total_valset_size": 7, "is_best_program": best}


def test_best_candidate_log_writes_and_logs_a_new_best(tmp_path, caplog):
    best = tmp_path / "best_prompt.md.j2"
    callback = search.BestCandidateLog(best)
    with caplog.at_level("INFO", logger="gepa_search"):
        callback.on_valset_evaluated(_valset_event("new text", best=True))
    assert best.read_text() == "new text"
    assert candidate_id("new text") in caplog.text and "new text" in caplog.text and "0.500" in caplog.text


def test_best_candidate_log_ignores_a_candidate_that_is_not_best(tmp_path, caplog):
    best = tmp_path / "best_prompt.md.j2"
    best.write_text("old best")
    with caplog.at_level("INFO", logger="gepa_search"):
        search.BestCandidateLog(best).on_valset_evaluated(_valset_event("worse text", best=False))
    assert best.read_text() == "old best"
    assert caplog.text == ""


def test_gepa_config_takes_the_callbacks(tmp_path):
    pytest.importorskip("gepa")
    callback = search.BestCandidateLog(tmp_path / "b")
    config = search.make_gepa_config(make_options(), {"base_url": "u"}, "k", tmp_path, [callback])
    assert config.callbacks == [callback]
