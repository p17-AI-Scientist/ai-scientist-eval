"""Command-line options that the prompt search and the skill search share.

Each option is an `Annotated` type with its help text. A command function uses
the type and gives the default from the DEFAULT_* constants, so that the two
commands have the same options with the same defaults.
"""

from enum import Enum
from typing import Annotated

import typer

# Budget in trials. GEPA spends len(val) trials on the seed, then per proposal
# 2 x minibatch trials (parent and child on the minibatch) and len(val) more
# if the child is better. With 8 validation tasks, 150 trials give 7 to 14
# proposals (see search.proposal_range).
DEFAULT_MAX_EVALS = 150
# Each task runs once (n_samples = 1), and GEPA keeps a child whose minibatch
# sum is higher than the parent's. 5 tasks make a chance difference less
# likely to decide than 3.
DEFAULT_MINIBATCH = 5
DEFAULT_FEEDBACK_CHARS = 2000
DEFAULT_MAX_PROMPT_CHARS = 4000
# Model ID on the agent's OpenAI-compatible endpoint.
DEFAULT_REFLECTION_MODEL = "RCP-AIaaS/Qwen/Qwen3.5-397B-A17B"


class Feedback(str, Enum):
    """What the reflection model gets for each step."""

    TRAJECTORY = "trajectory"  # the step scores and the agent's messages
    SCORES = "scores"  # the step scores only


ConfigOption = Annotated[
    list[str],
    typer.Option(
        "--config",
        "-c",
        help="Search config from optimization/configs/, for example "
        "optimization/configs/gepa_prompt_qwen.yaml. Repeat to merge more configs.",
    ),
]
RunNameOption = Annotated[
    str | None, typer.Option(help="Output folder name under jobs/gepa/. Default: gepa-<time>.")
]
ValTasksOption = Annotated[
    str | None,
    typer.Option(
        help="Comma-separated validation tasks. Default: gepa.val_tasks of the config, "
        "else all tasks of every third exam."
    ),
]
MaxEvalsOption = Annotated[int, typer.Option(help="Budget in trials.")]
MinibatchOption = Annotated[int, typer.Option(help="Train tasks for each reflection step.")]
ReflectionModelOption = Annotated[
    str | None,
    typer.Option(
        help="Model ID on the agent's endpoint. Default: gepa.reflection_model in the config, "
        f"else {DEFAULT_REFLECTION_MODEL}."
    ),
]
FeedbackOption = Annotated[
    Feedback,
    typer.Option(help="trajectory: the scores and the agent's messages. scores: the scores only."),
]
FeedbackCharsOption = Annotated[
    int, typer.Option(help="Maximum characters of agent messages for each step.")
]
MaxPromptCharsOption = Annotated[int, typer.Option(help="Longer candidates get 0 without a run.")]
DryRunOption = Annotated[bool, typer.Option(help="Show the settings and the task split, then stop.")]
ResumeOption = Annotated[
    bool,
    typer.Option(help="Continue the stopped run --run-name. The settings must be the same as in its settings.json."),
]
