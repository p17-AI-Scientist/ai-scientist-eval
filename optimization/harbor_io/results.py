"""Read the exam points and the agent messages of a finished Harbor trial.

The results never include verifier output: the judge text can quote the
reference solution (BLUE_DOC section 8).

Step points: the verifier of each step writes "points" = the exam points of
the step x the number of steps of the task, so that Harbor's trial "points"
(the mean over the steps) is the sum of the exam points. The exam points of a
step are therefore its "points" / the number of steps in task.toml. The
"reward" is not used: it is rounded to 4 decimals, and "points" is exact.
"""

import json
import tomllib
from pathlib import Path
from typing import Any

from harbor.models.trajectories.trajectory import Trajectory
from harbor.models.trial.config import TaskConfig

# (score from 0 to 1, side information for the reflection model)
Outcome = tuple[float, dict[str, Any]]


def step_max_points(task: TaskConfig) -> dict[str, float]:
    """max_points of each step, from [[metadata.steps]] in the cached task.toml.

    Returns:
        A fresh dict, step name -> max_points, in task.toml order. Its length is
        the number of steps of the task.

    Raises:
        ValueError: task.toml has no [[metadata.steps]], or a step has no
            max_points. The message names the task and the step.
    """
    toml_path = task.get_local_path() / "task.toml"
    steps = tomllib.loads(toml_path.read_text()).get("metadata", {}).get("steps") or []
    if not steps:
        raise ValueError(f"{toml_path}: no [[metadata.steps]]")
    missing = [s.get("name") for s in steps if s.get("max_points") is None]
    if missing:
        raise ValueError(f"{toml_path}: steps {missing} have no max_points")
    return {s["name"]: float(s["max_points"]) for s in steps}


def _result_steps(result: dict[str, Any]) -> dict[str, dict[str, Any]]:
    """step name -> step result of result.json."""
    return {step["step_name"]: step for step in result.get("step_results") or []}


def agent_messages(trajectory_path: Path, max_chars: int) -> str:
    """The agent's own messages and tool names in one step. No tool output."""
    if not trajectory_path.is_file():
        return ""
    trajectory = Trajectory.model_validate_json(trajectory_path.read_text())
    lines: list[str] = []
    for step in trajectory.steps:
        if step.source != "agent" or step.is_copied_context:
            continue
        if isinstance(step.message, str) and step.message.strip():
            lines.append(step.message.strip())
        for call in step.tool_calls or []:
            lines.append(f"[tool {call.function_name}] {json.dumps(call.arguments)[:200]}")
    text = "\n".join(lines)
    return text if len(text) <= max_chars else "...\n" + text[-max_chars:]


def infra_failure(trial_dir: Path) -> str | None:
    """The error type if a step of the task has no verifier result, else None.

    Examples: the agent install failed (no network), Docker did not start or
    died at step 2, the run was cancelled, or the judge failed. Such a failure
    says nothing about the candidate, so the missing steps must not count as 0.
    A step that the agent fails (AgentTimeoutError, NonZeroAgentExitCodeError)
    is still graded, so it is not an infrastructure failure.

    Returns:
        None if every step in task.toml has a verifier result. Otherwise the
        exception type of the trial, else of the first ungraded step, else
        "MissingSteps". "NoTrialResult" if result.json does not exist.
    """
    result_path = trial_dir / "result.json"
    if not result_path.is_file():
        return "NoTrialResult"
    result = json.loads(result_path.read_text())
    steps = _result_steps(result)
    task = TaskConfig.model_validate(result["config"]["task"])
    ungraded = [name for name in step_max_points(task) if not (steps.get(name) or {}).get("verifier_result")]
    if not ungraded:
        return None
    errors = [result.get("exception_info")] + [steps.get(name, {}).get("exception_info") for name in ungraded]
    return next((e.get("exception_type") for e in errors if e and e.get("exception_type")), "MissingSteps")


def read_trial(trial_dir: Path, with_messages: bool, max_chars: int) -> Outcome:
    """Score = exam points of the trial / maximum points of the task, in [0, 1].

    The exam points of a step are its verifier "points" / the number of steps
    in task.toml (see the module docstring). A step without a result counts 0.
    """
    result = json.loads((trial_dir / "result.json").read_text())
    task = TaskConfig.model_validate(result["config"]["task"])
    max_points = step_max_points(task)
    # The step count comes from task.toml, not from the trial: a trial with a
    # missing step still has its other step points scaled by every step.
    n_steps = len(max_points)
    steps, got = [], 0.0
    for step in result.get("step_results") or []:
        name = step["step_name"]
        rewards = (step.get("verifier_result") or {}).get("rewards") or {}
        points = float(rewards.get("points", 0.0)) / n_steps
        got += points
        info: dict[str, Any] = {"step": name, "points": points, "max_points": max_points.get(name)}
        if step.get("exception_info"):
            info["error"] = step["exception_info"].get("exception_type")
        if with_messages:
            info["agent_messages"] = agent_messages(
                trial_dir / "steps" / name / "agent" / "trajectory.json", max_chars
            )
        steps.append(info)
    total = sum(max_points.values())
    score = got / total if total else 0.0
    side_info: dict[str, Any] = {"task": task.get_task_id().get_name(), "score": score, "steps": steps}
    if result.get("exception_info"):
        side_info["error"] = result["exception_info"].get("exception_type")
    return score, side_info
