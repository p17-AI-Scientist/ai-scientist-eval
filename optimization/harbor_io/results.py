"""Read the exam points and the agent messages of a finished Harbor trial.

The results never include verifier output: the judge text can quote the
reference solution (BLUE_DOC section 8).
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
    """max_points of each step, from [[metadata.steps]] in the cached task.toml."""
    toml_path = task.get_local_path() / "task.toml"
    metadata = tomllib.loads(toml_path.read_text()).get("metadata", {})
    return {s["name"]: float(s["max_points"]) for s in metadata.get("steps", [])}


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
    """The error type if the trial stopped before the verifier graded any step.

    Examples: the agent install failed (no network), or Docker did not start.
    Such a failure says nothing about the prompt, so it must not count as 0.
    A step that the agent fails (for example a timeout) is graded, so it is not
    an infrastructure failure.
    """
    result_path = trial_dir / "result.json"
    if not result_path.is_file():
        return "NoTrialResult"
    result = json.loads(result_path.read_text())
    if not result.get("exception_info"):
        return None
    if any(step.get("verifier_result") for step in result.get("step_results") or []):
        return None
    return result["exception_info"].get("exception_type") or "UnknownError"


def read_trial(trial_dir: Path, with_messages: bool, max_chars: int) -> Outcome:
    """Score = exam points of the trial / maximum points of the task."""
    result = json.loads((trial_dir / "result.json").read_text())
    task = TaskConfig.model_validate(result["config"]["task"])
    max_points = step_max_points(task)
    steps, got = [], 0.0
    for step in result.get("step_results") or []:
        name = step["step_name"]
        rewards = (step.get("verifier_result") or {}).get("rewards") or {}
        points = float(rewards.get("points", 0.0))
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
