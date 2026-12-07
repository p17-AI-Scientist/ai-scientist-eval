"""The ATIF trajectory of a step, so that `harbor view` shows it."""

from datetime import UTC, datetime

from harbor.models.trajectories.agent import Agent
from harbor.models.trajectories.content import ContentPart, ImageSource
from harbor.models.trajectories.final_metrics import FinalMetrics
from harbor.models.trajectories.metrics import Metrics
from harbor.models.trajectories.step import Step
from harbor.models.trajectories.trajectory import Trajectory

from .logs import StepLog
from .messages import Content, content_text, image_media_type, image_parts

ATIF_SOURCE = {"system": "system", "user": "user", "assistant": "agent"}


def _message(content: Content, log: StepLog) -> str | list[ContentPart]:
    """The ATIF message of a content: the images as files in the log folder."""
    images = image_parts(content)
    if not images:
        return content_text(content)
    parts = [ContentPart(type="text", text=content_text(content))]
    for part in images:
        path = part["image_url"]["url"]
        parts.append(
            ContentPart(
                type="image",
                source=ImageSource(
                    media_type=image_media_type(path),
                    path=log.image_copy(path).relative_to(log.dir).as_posix(),
                ),
            )
        )
    return parts


def build_trajectory(history: list[dict], response, log: StepLog, agent: Agent) -> Trajectory:
    """The trajectory of the step that ends with the last message of `history`.

    The steps before the last two messages are marked as copied context: the
    model got them again in this call, but they belong to earlier steps.
    """
    usage = response.usage
    last = len(history) - 1
    steps = []
    for i, message in enumerate(history):
        fields = {}
        # In the first step (3 messages) the system prompt is new, not copied.
        if i < last - 1 and len(history) > 3:
            fields["is_copied_context"] = True
        if i == last:  # this step's reply
            fields.update(
                timestamp=datetime.now(UTC).isoformat(),
                model_name=agent.model_name,
                reasoning_content=response.reasoning_content or None,
                llm_call_count=1,
            )
            if usage is not None:
                fields["metrics"] = Metrics(
                    prompt_tokens=usage.prompt_tokens,
                    completion_tokens=usage.completion_tokens,
                    cached_tokens=usage.cache_tokens,
                    cost_usd=usage.cost_usd,
                )
        steps.append(
            Step(
                step_id=i + 1,
                source=ATIF_SOURCE[message["role"]],
                message=_message(message["content"], log),
                **fields,
            )
        )
    return Trajectory(
        schema_version="ATIF-v1.7",
        session_id=log.dir.parent.name,
        agent=agent,
        steps=steps,
        final_metrics=FinalMetrics(
            total_prompt_tokens=usage.prompt_tokens if usage else None,
            total_completion_tokens=usage.completion_tokens if usage else None,
            total_cached_tokens=usage.cache_tokens if usage else None,
            total_cost_usd=usage.cost_usd if usage else None,
            total_steps=len(steps),
        ),
    )
