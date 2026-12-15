"""Tests for analysis/gepa_diag.py: the failure class of a step and the adoption configs.

Run: uv run --group optimize --with pytest python -m pytest tests/test_gepa_diag.py -q
"""

import json
from pathlib import Path

import pytest
import yaml

from analysis.gepa_diag import SETUP_B_PROMPT, StepRow, adoption_configs, parse_run_log


def row(points, max_points=2.0, has_answer_file=True, exception=None) -> StepRow:
    return StepRow("job", "model", "task", "A", points, max_points, "llm", has_answer_file, exception, 0, 0)


@pytest.mark.parametrize(
    ("step", "failure"),
    [
        (row(2.0), ""),
        (row(1.0), "wrong"),
        (row(0.0, has_answer_file=False), "no_file"),
        (row(0.0, exception="NonZeroAgentExitCodeError"), "crash"),
        (row(None), "ungraded"),
    ],
    ids=["full", "wrong", "no-file", "crash", "ungraded"],
)
def test_step_failure_class(step, failure):
    assert step.failure == failure


def test_parse_run_log_reads_accepted_and_rejected_proposals(tmp_path: Path):
    log = tmp_path / "run_log.txt"
    log.write_text(
        "Iteration 0: Base program full valset score: 0.7 over 5 / 5 examples\n"
        "Iteration 1: Selected program 0 score: 0.7\n"
        "Iteration 1: New subsample score 0.4 is not better than old score 1.56, skipping\n"
        "Iteration 2: Selected program 0 score: 0.7\n"
        "Iteration 2: Accepted candidate (subsample score 2.94 -> 3.14); running full eval.\n"
        "Iteration 2: Val aggregate for new program: 0.708\n"
    )
    assert parse_run_log(log) == [
        {"iteration": 1, "parent": 0, "accepted": False, "old": 1.56, "new": 0.4, "val": None},
        {"iteration": 2, "parent": 0, "accepted": True, "old": 2.94, "new": 3.14, "val": 0.708},
    ]


def test_adoption_configs_rerun_seed_setup_b_and_top_candidates_on_validation_tasks(tmp_path: Path):
    run = tmp_path / "qwen-dev-hard-2"
    run.mkdir()
    (run / "settings.json").write_text(json.dumps({"seed": "seed.md.j2", "val": ["v1", "v2"]}))
    (run / "summary.json").write_text(json.dumps({"best": "c3", "candidates": [
        {"id": "c0", "val_score": 0.99},  # the seed: first candidate, never a "cand-" config
        {"id": "c1", "val_score": 0.5}, {"id": "c2", "val_score": 0.7}, {"id": "c3", "val_score": 0.9}]}))
    search_config = tmp_path / "search.yaml"
    search_config.write_text(yaml.safe_dump({
        "gepa": {"run_name": "x"}, "n_samples": 1,
        "agents": [{"name": "opencode-v2", "kwargs": {"version": "2.4.5"}}],
        "datasets": [{"name": "dev-hard"}]}))

    configs = adoption_configs(run, search_config, top=2, samples=3)

    assert list(configs) == ["seed", "setup-b", "cand-c3", "cand-c2"]
    prompts = {label: c["agents"][0]["kwargs"]["prompt_template_path"] for label, c in configs.items()}
    assert prompts == {"seed": "seed.md.j2", "setup-b": SETUP_B_PROMPT,
                       "cand-c3": str(run / "templates" / "c3.md.j2"),
                       "cand-c2": str(run / "templates" / "c2.md.j2")}
    for label, config in configs.items():
        assert "gepa" not in config
        assert config["n_samples"] == 3
        assert config["datasets"][0]["task_names"] == ["v1", "v2"]
        assert config["job_name"] == f"qwen-dev-hard-2-adopt-{label}"
        assert config["agents"][0]["kwargs"]["version"] == "2.4.5"
