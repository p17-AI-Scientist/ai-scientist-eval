"""Exam points of a Harbor trial: the one place of the score rule.

Users: the GEPA search score (`optimization.harbor_io.results`) and the
report (`analysis.report`). Change the rule here only.

The rule. A task has steps (exam parts). The `[[metadata.steps]]` of its
task.toml give the steps, in exam order, and the `max_points` of each step.
The verifier of each step writes "points" = the exam points of the step x the
number of steps of the task. Thus Harbor's trial "points" (the mean over the
steps) is the sum of the exam points when every step is graded. The exam
points of a step are its "points" / the number of steps in task.toml, never
/ the number of steps that ran: a trial with a missing step still has its
other step "points" multiplied by every step of the task. The "reward" is not
used: it is rounded to 4 decimals (2/3 is 0.6667), and "points" is exact.
"""

import tomllib
from pathlib import Path
from typing import Any

from harbor.models.trial.config import TaskConfig


def load_task_toml(task: TaskConfig | dict[str, Any]) -> dict[str, Any]:
    """The parsed task.toml of a trial's task.

    Args:
        task: the task config, or `config.task` of the trial's result.json.

    Raises:
        FileNotFoundError: the task is not in Harbor's local task cache.
    """
    if not isinstance(task, TaskConfig):
        task = TaskConfig.model_validate(task)
    path = Path(task.get_local_path()) / "task.toml"
    return tomllib.loads(path.read_text(encoding="utf-8"))


def step_max_points(task_toml: dict[str, Any]) -> dict[str, float | None]:
    """Maximum points of each step of a task.

    Args:
        task_toml: the parsed task.toml of the task.

    Returns:
        A fresh dict, step name -> `max_points` of the step, in task.toml
        order; None for a step without `max_points`. Its length is the number
        of steps of the task. A task without `[[metadata.steps]]` has one step,
        named "", with the `max_points` of `[metadata]` (None if absent).
    """
    metadata = task_toml.get("metadata") or {}
    steps = metadata.get("steps")
    if not steps:
        maximum = metadata.get("max_points")
        return {"": None if maximum is None else float(maximum)}
    return {s["name"]: None if s.get("max_points") is None else float(s["max_points"]) for s in steps}


def step_exam_points(step_result: dict[str, Any], n_steps: int) -> float | None:
    """The exam points of one step result.

    Args:
        step_result: one entry of `step_results` in result.json, or the whole
            result.json of a trial without `step_results`. Not changed.
        n_steps: the number of steps of the task in task.toml; >= 1.

    Returns:
        The verifier "points" / n_steps. None if the step has no verifier
        result or the verifier wrote no "points".
    """
    points = ((step_result.get("verifier_result") or {}).get("rewards") or {}).get("points")
    return None if points is None else float(points) / n_steps
