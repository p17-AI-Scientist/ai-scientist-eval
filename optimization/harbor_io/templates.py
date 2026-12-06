"""Harbor prompt templates: checks, IDs, and the rules for the optimizers.

A Harbor prompt template is a Jinja2 file that holds `{{ instruction }}`.
Harbor puts the instruction of each step into it.
"""

import hashlib
from pathlib import Path

from harbor.utils.templating import render_prompt_template
from jinja2 import TemplateError

INSTRUCTION_VAR = "{{ instruction }}"

TASK_CONTEXT = (
    "The agent works in a Linux sandbox with python3 (standard library only) and "
    "a shell. Each task is one exam problem with 1 to 10 parts. Each part is one "
    "step: the agent gets the instruction of that part only, keeps its session "
    "from the earlier parts, and writes its answer to the file that the "
    "instruction names, as JSON or Markdown. An LLM judge grades open-ended "
    "parts; code checks grade multiple-choice parts."
)

PROMPT_RULES = (
    "- Give general methods only: how to read the question, plan, calculate "
    "with python3, check the answer, and follow the answer format. Do not put "
    "facts about a subject, a question, or an answer into the prompt. The "
    "prompt must work on exams of other subjects.\n"
    "- The prompt is applied to every part of a task, not only the first part.\n"
    "- Keep the prompt short."
)


def candidate_id(template: str) -> str:
    """A short ID of the text, for file and job names. The same text gets the same ID."""
    return hashlib.sha256(template.encode()).hexdigest()[:10]


def check_template(template: str, path: Path, max_chars: int) -> str | None:
    """Return an error text if Harbor cannot use the template at `path`."""
    if template.count(INSTRUCTION_VAR) != 1:
        return f"The template must hold {INSTRUCTION_VAR} exactly once."
    if len(template) > max_chars:
        return f"The template has {len(template)} characters. The limit is {max_chars}."
    try:
        render_prompt_template(path, "test")
    except (TemplateError, ValueError) as exc:  # syntax errors, missing variables
        return f"Harbor cannot render the template: {exc}"
    return None


def split_preamble(template: str) -> str:
    """The text before `{{ instruction }}`. The variable must be at the end."""
    head, sep, tail = template.partition(INSTRUCTION_VAR)
    if not sep or tail.strip():
        raise ValueError(f"The template must end with {INSTRUCTION_VAR}.")
    return head.rstrip()


def wrap_preamble(preamble: str) -> str:
    """A template from free text: Jinja2 does not read the text, so braces are safe."""
    return f"{{% raw %}}{preamble.strip()}{{% endraw %}}\n\n{INSTRUCTION_VAR}\n"
