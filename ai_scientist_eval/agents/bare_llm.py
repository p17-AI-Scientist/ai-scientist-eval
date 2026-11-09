"""Setup A (bare model): one LLM call, no tools.

The agent sends the task instruction to the model once and writes the reply
to the answer file in the sandbox. It does not run commands for the model.
"""

import re
import shlex
from pathlib import PurePosixPath
from typing import override

from pydantic import Field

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

DEFAULT_SYSTEM_PROMPT = (
    "You answer exam questions. You cannot run tools, execute code, or write "
    "files. Reply only with the exact content of the answer file that the "
    "instructions ask for, in the format they ask for (e.g. Markdown or JSON). "
    "Your reply is saved verbatim as that file."
)

# Answer file named in the "How to submit" section, e.g. `/app/answer.json`.
ANSWER_PATH_RE = re.compile(r"`(/app/[^`\s]+)`")
# A reply that is one fenced code block, e.g. ```json\n{...}\n```.
FENCED_RE = re.compile(r"\A```[\w-]*\n(.*?)\n```\Z", re.DOTALL)


def find_answer_path(instruction: str) -> str | None:
    """Return the last `/app/...` path in the instruction, if any."""
    matches = ANSWER_PATH_RE.findall(instruction)
    return matches[-1] if matches else None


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

    # Same connection handling as Terminus-2, so configs/opencode_v2.yaml fields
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
    capabilities = AgentCapabilities(base_url=True, reasoning_effort=True)
    options_model = BareLLMOptions
    options: BareLLMOptions

    @staticmethod
    @override
    def name() -> str:
        return "bare-llm"

    @override
    def version(self) -> str:
        return "0.1.0"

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
        llm = self._build_llm()
        response = await llm.call(
            prompt=instruction,
            message_history=[
                {"role": "system", "content": self.options.system_prompt}
            ],
            logging_path=self.logs_dir / "llm_call.json",
        )

        target = PurePosixPath(
            self.options.answer_path
            or find_answer_path(instruction)
            or "/app/answer.md"
        )

        # Keep a host-side copy of the exchange for trajectory analysis.
        (self.logs_dir / "instruction.md").write_text(instruction)
        (self.logs_dir / "response.md").write_text(response.content)
        if response.reasoning_content:
            (self.logs_dir / "reasoning.md").write_text(response.reasoning_content)
        local_answer = self.logs_dir / f"answer{target.suffix}"
        local_answer.write_text(clean_reply(response.content, target))
        await environment.exec(command=f"mkdir -p {shlex.quote(str(target.parent))}")
        await environment.upload_file(source_path=local_answer, target_path=str(target))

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
        }
