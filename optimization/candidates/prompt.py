"""A Harbor prompt template as a candidate (Setup C).

A Harbor prompt template is a Jinja2 file that holds `{{ instruction }}`.
Harbor puts the instruction of each step into it. PromptTarget puts the
candidate into agents[0].kwargs.prompt_template_path.
"""

from pathlib import Path
from typing import Any

from harbor.utils.templating import render_prompt_template
from jinja2 import TemplateError

INSTRUCTION_VAR = "{{ instruction }}"

PROMPT_RULES = (
    "- Give general methods only: how to read the question, plan, calculate "
    "with python3, check the answer, and follow the answer format. Do not put "
    "facts about a subject, a question, or an answer into the prompt. The "
    "prompt must work on exams of other subjects.\n"
    "- The prompt is applied to every part of a task, not only the first part.\n"
    "- Keep the prompt short."
)


class PromptTarget:
    kind = "prompt"

    def __init__(self, max_chars: int):
        self.max_chars = max_chars

    def write(self, out_dir: Path, cid: str, text: str) -> Path:
        path = out_dir / "templates" / f"{cid}.md.j2"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
        return path

    def check(self, text: str, path: Path) -> str | None:
        return check_template(text, path, self.max_chars)

    def apply(self, agent: dict[str, Any], path: Path) -> None:
        agent["kwargs"] = {**(agent.get("kwargs") or {}), "prompt_template_path": str(path.resolve())}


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
