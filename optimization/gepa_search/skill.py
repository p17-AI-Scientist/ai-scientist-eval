"""GEPA search for the SKILL.md text of one Setup D skill.

Each candidate is the full text of SKILL.md. The runner copies the skill folder,
replaces SKILL.md, and adds the copy to the agent's skills, where it replaces
the skill of the same name (see optimization.candidates.skill). The scripts of
the skill, the other skills and the frozen Setup C prompt stay the same.

    uv run --group optimize --env-file .env python -m optimization.gepa_search.skill \\
        -c optimization/configs/gepa_skill_qwen.yaml \\
        --skill skills/exam-answering --max-evals 30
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
from optimization.candidates.skill import SKILL_FILE, SKILL_RULES, SkillTarget

OBJECTIVE = (
    "Improve the SKILL.md file of an agent skill for a coding agent that takes "
    "written university exams in computer science. The agent loads the skill "
    "when it needs it. Higher scores mean more exam points."
)

BACKGROUND = (
    f"{TASK_CONTEXT}\n\nThe agent also has a fixed prompt and other fixed skills. "
    "Only this SKILL.md changes.\n\nRules for the skill:\n"
    f"{SKILL_RULES}"
)

BEST_FILE = f"best_{SKILL_FILE}"


def build_spec(skill: Path, seed: Path | None, max_prompt_chars: int) -> SearchSpec:
    """The spec for a search on `skill`. Without `seed`, the search starts from the skill's SKILL.md.

    Raises:
        SystemExit: `skill` has no SKILL.md.
    """
    return SearchSpec(
        target=SkillTarget(skill, max_prompt_chars),
        seed_path=seed or skill / SKILL_FILE,
        objective=OBJECTIVE,
        background=BACKGROUND,
        best_file=BEST_FILE,
        skill_dir=skill,
    )


def main(
    config: ConfigOption,
    skill: Annotated[Path, typer.Option(help="The skill folder whose SKILL.md the search changes.")],
    seed: Annotated[
        Path | None, typer.Option(help="Start SKILL.md. Default: the SKILL.md of --skill.")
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
    """Search the SKILL.md of one Setup D skill with GEPA."""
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
    run_search(build_spec(skill, seed, max_prompt_chars), options)


if __name__ == "__main__":
    typer.run(main)
