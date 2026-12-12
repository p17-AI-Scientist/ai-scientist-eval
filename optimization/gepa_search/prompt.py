"""GEPA search for the prompt template of Setup C.

Each candidate is the full text of a Harbor prompt template: a Jinja2 file
that holds `{{ instruction }}`. Harbor puts the instruction of each step into
it. PromptTarget puts the candidate into agents[0].kwargs.prompt_template_path.

    uv run --group optimize --env-file .env python -m optimization.gepa_search.prompt \\
        -c optimization/configs/gepa_prompt_qwen.yaml \\
        --seed configs/prompts/harness_prompt_setup_c.md.j2 --max-evals 30
"""

from pathlib import Path
from typing import Annotated, Any

import typer
from harbor.utils.templating import render_prompt_template
from jinja2 import TemplateError

from optimization.gepa_search.core.options import (
    DEFAULT_FEEDBACK_CHARS,
    DEFAULT_MAX_EVALS,
    DEFAULT_MAX_PROMPT_CHARS,
    DEFAULT_MINIBATCH,
    DEFAULT_REFLECTION_MODEL,
    ConfigOption,
    DryRunOption,
    Feedback,
    FeedbackCharsOption,
    FeedbackOption,
    MaxEvalsOption,
    MaxPromptCharsOption,
    MinibatchOption,
    ReflectionModelOption,
    ResumeOption,
    RunNameOption,
    ValTasksOption,
)
from optimization.gepa_search.core.search import TASK_CONTEXT, SearchOptions, SearchSpec, parse_val_tasks, run_search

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
    """A runner.Target for a prompt template of at most max_chars (> 0) characters.

    The candidate goes to templates/<id>.md.j2 and into agents[0].kwargs.prompt_template_path.
    """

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


OBJECTIVE = (
    "Improve a prompt template for a coding agent that takes written university "
    "exams in computer science. The template wraps the instruction of each exam "
    "question part. Higher scores mean more exam points."
)

BACKGROUND = (
    f"{TASK_CONTEXT}\n\nRules for the template:\n"
    f"- Keep the line {INSTRUCTION_VAR} exactly once. Harbor puts the instruction of the part there.\n"
    f"{PROMPT_RULES}"
)

BEST_FILE = "best_prompt.md.j2"


def build_spec(seed: Path | None, max_prompt_chars: int) -> SearchSpec:
    """The spec for a prompt search. Without `seed`, run_search takes gepa.seed of the config."""
    return SearchSpec(
        target=PromptTarget(max_prompt_chars),
        seed_path=seed,
        objective=OBJECTIVE,
        background=BACKGROUND,
        best_file=BEST_FILE,
    )


def main(
    config: ConfigOption,
    seed: Annotated[
        Path | None,
        typer.Option(help="Start template. It must hold {{ instruction }} once. Default: gepa.seed of the config."),
    ] = None,
    run_name: RunNameOption = None,
    val_tasks: ValTasksOption = None,
    max_evals: MaxEvalsOption = DEFAULT_MAX_EVALS,
    minibatch: MinibatchOption = DEFAULT_MINIBATCH,
    reflection_model: ReflectionModelOption = DEFAULT_REFLECTION_MODEL,
    feedback: FeedbackOption = Feedback.TRAJECTORY,
    feedback_chars: FeedbackCharsOption = DEFAULT_FEEDBACK_CHARS,
    max_prompt_chars: MaxPromptCharsOption = DEFAULT_MAX_PROMPT_CHARS,
    dry_run: DryRunOption = False,
    resume: ResumeOption = False,
) -> None:
    """Search the Setup C prompt template with GEPA."""
    options = SearchOptions(
        configs=config,
        run_name=run_name,
        val_tasks=parse_val_tasks(val_tasks),
        max_evals=max_evals,
        minibatch=minibatch,
        reflection_model=reflection_model,
        feedback=feedback,
        feedback_chars=feedback_chars,
        dry_run=dry_run,
        resume=resume,
    )
    run_search(build_spec(seed, max_prompt_chars), options)


if __name__ == "__main__":
    typer.run(main)
