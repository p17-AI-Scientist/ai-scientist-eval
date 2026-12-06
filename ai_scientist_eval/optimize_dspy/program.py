"""The DSPy program: one predictor that runs a Harbor trial instead of an LLM call."""

from typing import Any

import dspy

from ai_scientist_eval.harbor_io.runner import HarborRunner
from ai_scientist_eval.harbor_io.templates import wrap_preamble


class ExamAttempt(dspy.Signature):
    """Placeholder. The instructions of this signature are the prompt that GEPA changes."""

    task: str = dspy.InputField(desc="Name of the exam task: one exam problem with 1 or more parts.")
    report: str = dspy.OutputField(desc="The points of each part, and what the agent wrote in it.")


def format_report(side_info: dict[str, Any]) -> str:
    """The trial as text: points, errors and agent messages of each step."""
    if "steps" not in side_info:
        return f"No result: {side_info.get('error', 'unknown error')}"
    lines = [f"Score: {side_info['score']:.2f}"]
    for step in side_info["steps"]:
        line = f"Part {step['step']}: {step['points']:g} of {step['max_points']:g} points"
        if step.get("error"):
            line += f", error {step['error']}"
        lines.append(line)
        if step.get("agent_messages"):
            lines.append(step["agent_messages"])
    return "\n".join(lines)


class HarborPredict(dspy.Predict):
    """A predictor whose 'LLM call' is one Harbor trial with the current instructions.

    GEPA puts each candidate prompt into `self.signature.instructions`. The
    predictor wraps it into a Harbor template, runs the task, and records a
    trace entry, as dspy.Predict does. GEPA reads that trace to build the
    examples for the reflection model.
    """

    def __init__(self, runner: HarborRunner, instructions: str):
        super().__init__(ExamAttempt.with_instructions(instructions))
        self.runner = runner

    def forward(self, **kwargs: Any) -> dspy.Prediction:
        task = kwargs["task"]
        template = wrap_preamble(self.signature.instructions)
        score, side_info = self.runner.run(template, [task])[task]
        prediction = dspy.Prediction(report=format_report(side_info), score=score)
        trace = dspy.settings.trace
        if trace is not None and dspy.settings.max_trace_size > 0:
            if len(trace) >= dspy.settings.max_trace_size:
                trace.pop(0)
            trace.append((self, {"task": task}, prediction))
        return prediction


class ExamTaker(dspy.Module):
    """The program that GEPA optimizes. It has 1 predictor: `attempt`."""

    def __init__(self, runner: HarborRunner, instructions: str):
        super().__init__()
        self.attempt = HarborPredict(runner, instructions)

    def forward(self, task: str) -> dspy.Prediction:
        return self.attempt(task=task)

    @property
    def instructions(self) -> str:
        return self.attempt.signature.instructions
