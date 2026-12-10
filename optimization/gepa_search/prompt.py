"""GEPA search for the prompt template of Setup C.

Each candidate is the full text of a Harbor prompt template. It replaces the
prompt_template_path of the agent in the config. The template must hold
`{{ instruction }}`, and Harbor applies it to each step of a task.

    uv run --group optimize --env-file .env python -m optimization.gepa_search.prompt \\
        -c optimization/configs/gepa_prompt_qwen.yaml \\
        --seed configs/prompts/exam_v0.md.j2 --max-evals 30
"""

from pathlib import Path
from typing import Annotated

import typer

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
from optimization.gepa_search.core.search import SearchOptions, SearchSpec, parse_val_tasks, run_search
from optimization.candidates.base import TASK_CONTEXT
from optimization.candidates.prompt import INSTRUCTION_VAR, PROMPT_RULES, PromptTarget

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


def build_spec(seed: Path, max_prompt_chars: int) -> SearchSpec:
    return SearchSpec(
        target=PromptTarget(max_prompt_chars),
        seed_path=seed,
        objective=OBJECTIVE,
        background=BACKGROUND,
        best_file=BEST_FILE,
    )


def main(
    config: ConfigOption,
    seed: Annotated[Path, typer.Option(help="Start template. It must hold {{ instruction }} once.")],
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
        max_prompt_chars=max_prompt_chars,
        dry_run=dry_run,
        resume=resume,
    )
    run_search(build_spec(seed, max_prompt_chars), options)


if __name__ == "__main__":
    typer.run(main)
