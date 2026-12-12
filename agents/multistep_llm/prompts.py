"""The text that the agent sends to the model.

The system prompt is a file in configs/prompts/, so that a config can choose
its version (MultistepLLMOptions.system_prompt_path). The other prompts stay here.

A backslash at the end of a line joins it to the next line, so each prompt is
one paragraph on the wire.
"""

from pathlib import Path

# The system prompt that a config gets when it sets no system_prompt_path.
DEFAULT_SYSTEM_PROMPT_PATH = (
    Path(__file__).resolve().parents[2] / "configs/prompts/bare_llm_prompt_setup_a.md"
)


def read_system_prompt(path: str | Path) -> str:
    """The system prompt in the file at `path`, without leading or trailing whitespace.

    A relative `path` is relative to the current directory (the repository root
    when Harbor runs a config from there). Raises OSError if the file cannot be
    read, and ValueError if the file holds only whitespace.
    """
    text = Path(path).read_text().strip()
    if not text:
        raise ValueError(f"{path}: the system prompt file is empty")
    return text


# The follow-up message when the reply for a `.json` answer file has no JSON,
# or JSON without the keys of the shape (see MultistepLLMOptions.max_json_followups).
JSON_FOLLOWUP = """\
Your reply has no valid JSON in the required shape. Reply only with the JSON object that the \
instructions ask for, with no other text."""


def json_followup_prompt(shape: str | None) -> str:
    """The follow-up message; it quotes `shape`, the JSON shape of the instruction.

    With the shape, the model only fills in a template. Without it (None), the
    model answered a follow-up with prose again in a test run.
    """
    if shape is None:
        return JSON_FOLLOWUP
    return f"{JSON_FOLLOWUP} Use this shape:\n\n```json\n{shape}\n```"


# The history keeps this in place of an empty reply: some APIs reject an empty
# assistant message before the last one.
EMPTY_REPLY = "(empty reply)"
