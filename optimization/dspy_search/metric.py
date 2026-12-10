"""The GEPA metric: the trial score, and text feedback for the reflection model.

DSPy's reflection prompt shows only the current instructions and, for each
example, the inputs, the outputs and this feedback. It has no field for the
task context or the rules. Thus the feedback carries them.
"""

import dspy

from optimization.candidates.base import TASK_CONTEXT
from optimization.candidates.prompt import PROMPT_RULES

FEEDBACK_CONTEXT = (
    "The instructions are a prompt for a coding agent that takes written university "
    f"exams in computer science. Harbor puts the prompt before the text of each part.\n{TASK_CONTEXT}\n"
    f"Rules for new instructions:\n{PROMPT_RULES}"
)


def exam_metric(
    gold: dspy.Example,
    pred: dspy.Prediction,
    trace: object = None,
    pred_name: str | None = None,
    pred_trace: object = None,
) -> dspy.Prediction:
    """Score = exam points / maximum points. The report already has the points of each part."""
    score = float(pred.get("score", 0.0))
    if score >= 1.0:
        summary = "The agent got all points of this task."
    else:
        summary = f"The agent got {score:.0%} of the points. The outputs show the points of each part."
    return dspy.Prediction(score=score, feedback=f"{summary}\n\n{FEEDBACK_CONTEXT}")
