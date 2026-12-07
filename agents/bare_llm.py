"""Setup A (bare model): one LLM call per step, no tools.

The agent sends each step's instruction to the model once and writes the reply
to the answer file in the sandbox. It does not run commands for the model.

A task with several steps does not repeat the earlier steps in each instruction.
So the agent keeps the message history in messages.json in its log folder and
sends it again with each later step (Harbor calls resume() for those steps).

An instruction can refer to figures in the sandbox, e.g.
"Figures: `/app/images/step-10-1.png`". The agent copies each figure to the
images/ folder of its log folder and sends it with the instruction as an image.
messages.json keeps only the sandbox path of each image; the agent adds the image
data again at each call.
"""

import base64
import copy
import json
import mimetypes
import re
import shlex
from datetime import UTC, datetime
from pathlib import Path, PurePosixPath
from typing import Any, override

from harbor.agents.agent_auth_resolution import (
    ModelConnectionSpec,
    ProviderAccess,
    require_api_key_for_default_endpoint,
)
from harbor.agents.base import BaseAgent
from harbor.agents.capabilities import AgentCapabilities
from harbor.agents.options import AgentOptions
from harbor.environments.base import BaseEnvironment
from harbor.llms.lite_llm import LiteLLM
from harbor.llms.litellm_config import (
    LITELLM_BASE_URL_OVERRIDES,
    litellm_api_base,
    litellm_credential_kwargs,
)
from harbor.models.agent.context import AgentContext, ModelUsage
from harbor.models.model_api_format import ModelApiFormat
from harbor.models.trajectories.agent import Agent
from harbor.models.trajectories.content import ContentPart, ImageSource
from harbor.models.trajectories.final_metrics import FinalMetrics
from harbor.models.trajectories.metrics import Metrics
from harbor.models.trajectories.step import Step
from harbor.models.trajectories.trajectory import Trajectory
from pydantic import Field

DEFAULT_SYSTEM_PROMPT = (
    "You answer exam questions. You cannot run tools, execute code, or write "
    "files. Reply only with the exact content of the answer file that the "
    "instructions ask for, in the format they ask for (e.g. Markdown or JSON). "
    "Your reply is saved verbatim as that file."
)

# A sandbox path in backticks. The last one in an instruction is the answer
# file of the step, e.g. `/app/answers/A.json`.
ANSWER_PATH_RE = re.compile(r"`(/app/[^`\s]+)`")
# A sandbox path of an image in backticks, e.g. `/app/images/step-10-1.png`.
IMAGE_PATH_RE = re.compile(r"`(/app/[^`\s]+\.(?:png|jpe?g|gif|webp))`", re.IGNORECASE)
# The folder in the agent log folder for the copies of the images.
IMAGE_DIR = "images"
# A reply that is one fenced code block, e.g. ```json\n{...}\n```.
FENCED_RE = re.compile(r"\A```[\w-]*\n(.*?)\n```\Z", re.DOTALL)
# The message history of the task. It is in the agent log folder, which Harbor
# keeps between the steps of a task.
HISTORY_FILE = "messages.json"
TRAJECTORY_FILE = "trajectory.json"
ATIF_SOURCE = {"system": "system", "user": "user", "assistant": "agent"}


def find_answer_path(instruction: str) -> str | None:
    """Return the last `/app/...` path in the instruction, if any."""
    matches = ANSWER_PATH_RE.findall(instruction)
    return matches[-1] if matches else None


def find_image_paths(instruction: str) -> list[str]:
    """Return the `/app/...` image paths in the instruction, in order, once each."""
    return list(dict.fromkeys(IMAGE_PATH_RE.findall(instruction)))


def user_content(instruction: str, image_paths: list[str]) -> str | list[dict]:
    """The content of the user message, as messages.json keeps it.

    Text only: the instruction. With images: a text part, then one image_url part
    for each image, with its sandbox path as the URL. to_wire() replaces the paths
    with the image data before the call.
    """
    if not image_paths:
        return instruction
    return [
        {"type": "text", "text": instruction},
        *({"type": "image_url", "image_url": {"url": path}} for path in image_paths),
    ]


def image_parts(content: str | list[dict]) -> list[dict]:
    """The image_url parts of a message content."""
    if isinstance(content, str):
        return []
    return [part for part in content if part.get("type") == "image_url"]


def content_text(content: str | list[dict]) -> str:
    """The text of a message content, without its images."""
    if isinstance(content, str):
        return content
    return "\n".join(part["text"] for part in content if part.get("type") == "text")


def image_media_type(path: str) -> str:
    media_type, _ = mimetypes.guess_type(path)
    return media_type or "image/png"


def clean_reply(content: str, target: PurePosixPath) -> str:
    """Trim whitespace; for non-Markdown files, unwrap a single code fence."""
    text = content.strip()
    if target.suffix != ".md":
        match = FENCED_RE.match(text)
        if match:
            text = match.group(1).strip()
    return text + "\n"


class BareLLMOptions(AgentOptions):
    answer_path: str | None = Field(
        default=None,
        description=(
            "Sandbox path for the model reply. None: use the last `/app/...` "
            "path in the instruction, else /app/answer.md."
        ),
    )
    system_prompt: str = Field(
        default=DEFAULT_SYSTEM_PROMPT,
        description="System message sent before the instruction.",
    )
    temperature: float | None = Field(
        default=None, description="Sampling temperature. None uses the model default."
    )
    reasoning_effort: str | None = Field(
        default=None, description="Reasoning effort, if the model supports it."
    )
    llm_kwargs: dict | None = Field(
        default=None, description="Extra LiteLLM constructor kwargs."
    )
    strip_provider_prefix: bool = Field(
        default=True,
        description=(
            "With model_api_format set, drop the first segment of model_name "
            "(the provider, as OpenCode does) before sending it, e.g. "
            "swissai/RCP-AIaaS/Qwen/X -> RCP-AIaaS/Qwen/X."
        ),
    )


class BareLLMAgent(BaseAgent):
    """A single LLM call wrapped in a Harbor agent."""

    # Same connection handling as Terminus-2, so the agent fields of configs/*.yaml
    # (base_url, model_api_key_name, model_api_format) work unchanged.
    MODEL_CONNECTION = ModelConnectionSpec(
        base_url_destination_names={"default": None},
        base_url_overrides=LITELLM_BASE_URL_OVERRIDES,
        agent_provider_access=ProviderAccess(
            api_key_candidate_names=["OPENAI_API_KEY", "ANTHROPIC_API_KEY"],
            base_url_candidate_names=["OPENAI_BASE_URL", "OPENAI_API_BASE"],
        ),
        supported_api_formats=[
            ModelApiFormat.OPENAI_CHAT_COMPLETIONS,
            ModelApiFormat.OPENAI_RESPONSES,
            ModelApiFormat.ANTHROPIC_MESSAGES,
        ],
    )
    capabilities = AgentCapabilities(base_url=True, reasoning_effort=True, resume=True)
    options_model = BareLLMOptions
    options: BareLLMOptions

    @staticmethod
    @override
    def name() -> str:
        return "bare-llm"

    @override
    def version(self) -> str:
        return "0.3.0"

    @classmethod
    @override
    def check_model_credentials(cls, connection, *, kwargs, env, explicit_env=None):
        require_api_key_for_default_endpoint(connection, cls.name())

    def _build_llm(self) -> LiteLLM:
        if not self.model_name:
            raise ValueError("bare-llm needs model_name")
        connection = self.model_connection
        llm_kwargs = dict(self.options.llm_kwargs or {})
        if self.options.temperature is not None:
            llm_kwargs["temperature"] = self.options.temperature
        model_name = self.model_name
        if self._model_api_format:
            skip_parsing = self.skip_model_parsing
            if self.options.strip_provider_prefix and "/" in model_name:
                # The rest of the name is the exact wire model ID.
                model_name = model_name.split("/", 1)[1]
                skip_parsing = True
            llm_kwargs["model_api_format"] = self._model_api_format
            llm_kwargs["skip_model_parsing"] = skip_parsing
        llm_kwargs.update(
            litellm_credential_kwargs(
                connection,
                explicit_env=self._extra_env,
                model_kwargs=self.options.llm_kwargs,
            )
        )
        return LiteLLM(
            model_name=model_name,
            api_base=litellm_api_base(
                connection, model_api_format=self._model_api_format
            ),
            reasoning_effort=self.options.reasoning_effort,
            use_responses_api=(
                connection.model_api_format == ModelApiFormat.OPENAI_RESPONSES
            ),
            **llm_kwargs,
        )

    @override
    async def setup(self, environment: BaseEnvironment) -> None:
        return

    @override
    async def run(
        self,
        instruction: str,
        environment: BaseEnvironment,
        context: AgentContext,
    ) -> None:
        history = [{"role": "system", "content": self.options.system_prompt}]
        await self._answer(instruction, history, environment, context)

    @override
    async def resume(
        self,
        instruction: str,
        environment: BaseEnvironment,
        context: AgentContext,
    ) -> None:
        history_path = self.logs_dir / HISTORY_FILE
        if not history_path.exists():
            # Do not start again with an empty history: the model would not see the
            # earlier steps.
            raise RuntimeError(f"bare-llm cannot resume: {history_path} not found")
        history = json.loads(history_path.read_text())
        await self._answer(instruction, history, environment, context)

    async def _sync_logs_to_environment(self, environment: BaseEnvironment) -> None:
        """Make the sandbox log folder a copy of the host log folder.

        Without a bind mount, Harbor copies the sandbox log folder over the host
        log folder after each step. On a resumed step the sandbox still holds the
        logs of step 1, so the copy would replace messages.json with the old one.
        """
        sandbox_dir = self.environment_logs_dir
        if environment.is_path_mounted(sandbox_dir, self.logs_dir):
            return
        folder = shlex.quote(sandbox_dir.as_posix())
        result = await environment.exec(
            command=f"mkdir -p {folder} && find {folder} -mindepth 1 -delete", user="root"
        )
        if result.return_code != 0:
            raise RuntimeError(f"bare-llm cannot empty {folder}: {result.stderr}")
        await environment.upload_dir(source_dir=self.logs_dir, target_dir=sandbox_dir.as_posix())

    def _image_copy(self, sandbox_path: str) -> Path:
        """The path of the copy of a sandbox image in the log folder."""
        return self.logs_dir / IMAGE_DIR / PurePosixPath(sandbox_path).relative_to("/app")

    async def _fetch_images(self, paths: list[str], environment: BaseEnvironment) -> None:
        """Copy the images from the sandbox to the log folder, if not there yet."""
        for path in paths:
            local = self._image_copy(path)
            if local.exists():
                continue
            local.parent.mkdir(parents=True, exist_ok=True)
            try:
                await environment.download_file(source_path=path, target_path=local)
            except Exception as error:
                raise RuntimeError(f"bare-llm cannot read image {path}: {error}") from error
            if not local.is_file() or local.stat().st_size == 0:
                local.unlink(missing_ok=True)
                raise RuntimeError(f"bare-llm cannot read image {path}: no data")

    def _to_wire(self, messages: list[dict]) -> list[dict]:
        """A copy of the messages with the image data in place of the sandbox paths.

        For the Responses API, the parts get its types (input_text, input_image).
        """
        responses_api = self.model_connection.model_api_format == ModelApiFormat.OPENAI_RESPONSES
        wire = copy.deepcopy(messages)
        for message in wire:
            content = message["content"]
            if isinstance(content, str):
                continue
            parts = []
            for part in content:
                if part.get("type") == "image_url":
                    path = part["image_url"]["url"]
                    data = base64.b64encode(self._image_copy(path).read_bytes()).decode("ascii")
                    url = f"data:{image_media_type(path)};base64,{data}"
                    part = (
                        {"type": "input_image", "image_url": url}
                        if responses_api
                        else {"type": "image_url", "image_url": {"url": url}}
                    )
                elif part.get("type") == "text" and responses_api:
                    part = {"type": "input_text", "text": part["text"]}
                parts.append(part)
            message["content"] = parts
        return wire

    def _trajectory_message(self, content: str | list[dict]) -> str | list[ContentPart]:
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
                        path=self._image_copy(path).relative_to(self.logs_dir).as_posix(),
                    ),
                )
            )
        return parts

    def _write_trajectory(self, history: list[dict[str, Any]], response) -> None:
        """Write the step as an ATIF trajectory, so that `harbor view` shows it.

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
                    model_name=self.model_name,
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
                    message=self._trajectory_message(message["content"]),
                    **fields,
                )
            )
        trajectory = Trajectory(
            schema_version="ATIF-v1.7",
            session_id=self.logs_dir.parent.name,
            agent=Agent(name=self.name(), version=self.version(), model_name=self.model_name),
            steps=steps,
            final_metrics=FinalMetrics(
                total_prompt_tokens=usage.prompt_tokens if usage else None,
                total_completion_tokens=usage.completion_tokens if usage else None,
                total_cached_tokens=usage.cache_tokens if usage else None,
                total_cost_usd=usage.cost_usd if usage else None,
                total_steps=len(steps),
            ),
        )
        (self.logs_dir / TRAJECTORY_FILE).write_text(
            json.dumps(trajectory.to_json_dict(), indent=2, ensure_ascii=False)
        )

    async def _answer(
        self,
        instruction: str,
        history: list[dict[str, Any]],
        environment: BaseEnvironment,
        context: AgentContext,
    ) -> None:
        """Answer one step: one model call, then the answer file in the sandbox.

        Appends the instruction (with its images) and the reply to `history`, and
        writes it to messages.json. Writes the step files (instruction.md,
        response.md, reasoning.md, llm_call.json, trajectory.json) to the log
        folder, and the images to images/.
        """
        # The log folder of a resumed step still holds the files of the step before.
        # Delete them before the call, so a failed step does not show them as its own.
        step_files = [
            "instruction.md",
            "response.md",
            "reasoning.md",
            "llm_call.json",
            TRAJECTORY_FILE,
        ]
        for stale in [*(self.logs_dir / f for f in step_files), *self.logs_dir.glob("answer.*")]:
            stale.unlink(missing_ok=True)
        await self._sync_logs_to_environment(environment)

        content = user_content(instruction, find_image_paths(instruction))
        # The earlier steps can refer to images too: copy all of them, in case the
        # log folder of this step does not have them.
        await self._fetch_images(
            [
                part["image_url"]["url"]
                for message in [*history, {"content": content}]
                for part in image_parts(message["content"])
            ],
            environment,
        )
        wire_history = self._to_wire(history)
        [wire_prompt] = self._to_wire([{"role": "user", "content": content}])

        llm = self._build_llm()
        response = await llm.call(
            # LiteLLM puts the prompt as the content of the user message, so a
            # list of content parts (text and images) works too.
            prompt=wire_prompt["content"],
            message_history=wire_history,
            logging_path=self.logs_dir / "llm_call.json",
        )

        target = PurePosixPath(
            self.options.answer_path
            or find_answer_path(instruction)
            or "/app/answer.md"
        )

        history += [
            {"role": "user", "content": content},
            # Some APIs reject an empty assistant message before the last one.
            {"role": "assistant", "content": response.content or "(empty reply)"},
        ]
        (self.logs_dir / HISTORY_FILE).write_text(json.dumps(history, indent=2))
        self._write_trajectory(history, response)

        (self.logs_dir / "instruction.md").write_text(instruction)
        (self.logs_dir / "response.md").write_text(response.content)
        if response.reasoning_content:
            (self.logs_dir / "reasoning.md").write_text(response.reasoning_content)
        local_answer = self.logs_dir / f"answer{target.suffix}"
        local_answer.write_text(clean_reply(response.content, target))
        await environment.exec(command=f"mkdir -p {shlex.quote(str(target.parent))}")
        await environment.upload_file(source_path=local_answer, target_path=str(target))
        await self._sync_logs_to_environment(environment)

        usage = response.usage
        if usage is not None:
            context.n_input_tokens = usage.prompt_tokens
            context.n_cache_tokens = usage.cache_tokens
            context.n_output_tokens = usage.completion_tokens
            context.cost_usd = usage.cost_usd
            context.model_usage = {
                response.model_name
                or self.model_name: ModelUsage(
                    n_input_tokens=usage.prompt_tokens,
                    n_cache_tokens=usage.cache_tokens,
                    n_output_tokens=usage.completion_tokens,
                    cost_usd=usage.cost_usd,
                )
            }
        context.metadata = {
            "answer_path": str(target),
            "answer_chars": len(response.content),
            "has_reasoning": bool(response.reasoning_content),
            "n_images": len(image_parts(content)),
        }
