"""StepLog: the files in the agent log folder.

Harbor keeps the log folder between the steps of a task. So the folder holds the
message history (messages.json) and the image copies for all steps, and the step
files (instruction.md, response.md, ...) of the last step only.
"""

import json
from pathlib import Path, PurePosixPath

from harbor.models.trajectories.trajectory import Trajectory

HISTORY_FILE = "messages.json"
TRAJECTORY_FILE = "trajectory.json"
LLM_CALL_FILE = "llm_call.json"
# The log of the JSON follow-up calls and their replies (see agent.py). The
# first follow-up has these names; follow-up n >= 2 adds "_n" before the suffix.
FOLLOWUP_LLM_CALL_FILE = "llm_call_followup.json"
FOLLOWUP_RESPONSE_FILE = "followup_response.md"
# The folder for the copies of the sandbox images.
IMAGE_DIR = "images"
# The files of one step. A new step deletes the files of the step before.
STEP_FILES = (
    "instruction.md",
    "response.md",
    "reasoning.md",
    LLM_CALL_FILE,
    TRAJECTORY_FILE,
)
# The follow-up files of one step, with any number.
FOLLOWUP_FILE_GLOBS = ("llm_call_followup*.json", "followup_response*.md")


def _numbered(name: str, number: int) -> str:
    """`name` for follow-up `number` >= 1: unchanged for 1, "x_2.md" for 2."""
    if number == 1:
        return name
    stem, suffix = name.rsplit(".", 1)
    return f"{stem}_{number}.{suffix}"


class StepLog:
    def __init__(self, logs_dir: Path):
        self.dir = logs_dir

    @property
    def llm_call_path(self) -> Path:
        return self.dir / LLM_CALL_FILE

    def followup_llm_call_path(self, number: int) -> Path:
        """The LiteLLM log of follow-up call `number` (1, 2, ...) of the step."""
        return self.dir / _numbered(FOLLOWUP_LLM_CALL_FILE, number)

    def clear_step_files(self) -> None:
        """Delete the step files of the step before.

        Do this before the call, so a failed step does not show them as its own.
        """
        followups = [p for pattern in FOLLOWUP_FILE_GLOBS for p in self.dir.glob(pattern)]
        for stale in [*(self.dir / name for name in STEP_FILES), *followups, *self.dir.glob("answer.*")]:
            stale.unlink(missing_ok=True)

    def load_history(self) -> list[dict]:
        path = self.dir / HISTORY_FILE
        if not path.exists():
            # Do not start again with an empty history: the model would not see
            # the earlier steps.
            raise RuntimeError(f"multistep-llm cannot resume: {path} not found")
        return json.loads(path.read_text())

    def save_history(self, history: list[dict]) -> None:
        (self.dir / HISTORY_FILE).write_text(json.dumps(history, indent=2))

    def image_copy(self, sandbox_path: str) -> Path:
        """The path of the copy of a sandbox image."""
        return self.dir / IMAGE_DIR / PurePosixPath(sandbox_path).relative_to("/app")

    def read_image(self, sandbox_path: str) -> bytes:
        return self.image_copy(sandbox_path).read_bytes()

    def write_step_files(self, instruction: str, response: str, reasoning: str | None) -> None:
        (self.dir / "instruction.md").write_text(instruction)
        (self.dir / "response.md").write_text(response)
        if reasoning:
            (self.dir / "reasoning.md").write_text(reasoning)

    def write_followup_response(self, number: int, response: str) -> None:
        """Write the reply of follow-up call `number` (1, 2, ...) of the step."""
        (self.dir / _numbered(FOLLOWUP_RESPONSE_FILE, number)).write_text(response)

    def write_answer(self, text: str, suffix: str) -> Path:
        """Write the answer file here first. sandbox.upload_answer() copies it."""
        path = self.dir / f"answer{suffix}"
        path.write_text(text)
        return path

    def write_trajectory(self, trajectory: Trajectory) -> None:
        (self.dir / TRAJECTORY_FILE).write_text(
            json.dumps(trajectory.to_json_dict(), indent=2, ensure_ascii=False)
        )
