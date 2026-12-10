"""What all candidate kinds share: the Target protocol, candidate IDs, and the task context."""

import hashlib
from pathlib import Path
from typing import Any, Protocol

TASK_CONTEXT = (
    "The agent works in a Linux sandbox with python3 (standard library only) and "
    "a shell. Each task is one exam problem with 1 to 10 parts. Each part is one "
    "step: the agent gets the instruction of that part only, keeps its session "
    "from the earlier parts, and writes its answer to the file that the "
    "instruction names, as JSON or Markdown. An LLM judge grades open-ended "
    "parts; code checks grade multiple-choice parts."
)


class Target(Protocol):
    """Where a candidate text goes in the agent config.

    The runner writes each candidate to a file, checks it, and puts the file
    into the agent config of the job.
    """

    kind: str  # "prompt" or "skill"

    def write(self, out_dir: Path, cid: str, text: str) -> Path:
        """Write the candidate under out_dir. Return the path to give to apply()."""
        ...

    def check(self, text: str, path: Path) -> str | None:
        """Return an error text if the candidate is not valid, else None."""
        ...

    def apply(self, agent: dict[str, Any], path: Path) -> None:
        """Change the agent config in place, so that the agent uses the candidate."""
        ...


def candidate_id(text: str) -> str:
    """A short ID of the text, for file and job names. The same text gets the same ID."""
    return hashlib.sha256(text.encode()).hexdigest()[:10]
