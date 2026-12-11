"""BareLLMAgent: the Harbor agent. It wires the steps of one answer together."""

from pathlib import PurePosixPath
from typing import Literal, override

from harbor.agents.agent_auth_resolution import require_api_key_for_default_endpoint
from harbor.agents.base import BaseAgent
from harbor.agents.capabilities import AgentCapabilities
from harbor.agents.options import AgentOptions
from harbor.environments.base import BaseEnvironment
from harbor.llms.lite_llm import LiteLLM
from harbor.models.agent.context import AgentContext, ModelUsage
from harbor.models.trajectories.agent import Agent
from pydantic import Field

from . import sandbox
from .llm import MODEL_CONNECTION, build_llm, total_usage, uses_responses_api
from .logs import StepLog
from .messages import (
    Content,
    answer_target,
    clean_reply,
    find_image_paths,
    find_json_shape,
    image_parts,
    image_paths_in,
    lacks_json,
    single_turn_content,
    to_wire,
    user_content,
)
from .prompts import (
    DEFAULT_SYSTEM_PROMPT_PATH,
    EMPTY_REPLY,
    json_followup_prompt,
    read_system_prompt,
)
from .trajectory import build_trajectory


class BareLLMOptions(AgentOptions):
    answer_path: str | None = Field(
        default=None,
        description=(
            "Sandbox path for the model reply. None: use the last `/app/...` "
            "path in the instruction, else /app/answer.md."
        ),
    )
    system_prompt_path: str = Field(
        default=str(DEFAULT_SYSTEM_PROMPT_PATH),
        description=(
            "File with the system message sent before the instruction. A "
            "relative path is relative to the current directory."
        ),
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
    context_mode: Literal["single_turn", "chat"] = Field(
        default="single_turn",
        description=(
            "How the earlier parts of the same problem reach the model. "
            "single_turn: one user message that holds their questions, so the "
            "call has no chat history and the model gets no reply of its own "
            "back. chat: one user and one assistant message for each earlier "
            "part, as a conversation."
        ),
    )
    json_followup: bool = Field(
        default=True,
        description=(
            "If the reply for a `.json` answer file has no JSON, ask the model "
            "once more for the JSON only. False: always one call per step."
        ),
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
    """One LLM call per step (two for a missing JSON answer) in a Harbor agent."""

    MODEL_CONNECTION = MODEL_CONNECTION
    capabilities = AgentCapabilities(base_url=True, reasoning_effort=True, resume=True)
    options_model = BareLLMOptions
    options: BareLLMOptions

    @staticmethod
    @override
    def name() -> str:
        return "bare-llm"

    @override
    def version(self) -> str:
        return "0.5.0"

    @classmethod
    @override
    def check_model_credentials(cls, connection, *, kwargs, env, explicit_env=None):
        require_api_key_for_default_endpoint(connection, cls.name())

    @override
    async def setup(self, environment: BaseEnvironment) -> None:
        return

    @override
    async def run(
        self, instruction: str, environment: BaseEnvironment, context: AgentContext
    ) -> None:
        system_prompt = read_system_prompt(self.options.system_prompt_path)
        history = [{"role": "system", "content": system_prompt}]
        await self._answer(instruction, history, environment, context)

    @override
    async def resume(
        self, instruction: str, environment: BaseEnvironment, context: AgentContext
    ) -> None:
        history = StepLog(self.logs_dir).load_history()
        await self._answer(instruction, history, environment, context)

    async def _answer(
        self,
        instruction: str,
        history: list[dict],
        environment: BaseEnvironment,
        context: AgentContext,
    ) -> None:
        """Answer one step: one model call, then the answer file in the sandbox.

        Appends the instruction (with its images) and the first reply to
        `history`. A JSON follow-up call (see BareLLMOptions.json_followup)
        is never added to `history`, so later steps do not see it.
        """
        log = StepLog(self.logs_dir)
        log.clear_step_files()
        await self._sync_logs(environment)

        # 1. Build the prompt. Earlier steps can refer to images too: copy all of
        #    them, in case the log folder of this step does not have them.
        image_paths = find_image_paths(instruction)
        n_earlier_parts = sum(1 for message in history if message["role"] == "user")
        prompt = {"role": "user", "content": user_content(instruction, image_paths)}
        await sandbox.fetch_images(environment, image_paths_in([*history, prompt]), log)
        *wire_history, wire_prompt = to_wire(
            self._payload(history, prompt, instruction, image_paths),
            read_image=log.read_image,
            responses_api=uses_responses_api(self.model_connection),
        )

        # 2. Call the model. LiteLLM puts the prompt as the content of the user
        #    message, so a list of content parts (text and images) works too.
        llm = self._build_llm()
        response = await llm.call(
            prompt=wire_prompt["content"],
            message_history=wire_history,
            logging_path=log.llm_call_path,
        )
        reply = {"role": "assistant", "content": response.content or EMPTY_REPLY}
        history += [prompt, reply]
        log.save_history(history)

        # 3. If the answer file must be JSON and the reply has none, ask once
        #    more. The model often explains the answer and leaves out the JSON.
        target = answer_target(instruction, self.options.answer_path)
        responses = [response]
        step_messages = history
        if self.options.json_followup and lacks_json(response.content, target):
            followup_prompt = json_followup_prompt(find_json_shape(instruction))
            followup = await llm.call(
                prompt=followup_prompt,
                message_history=[*wire_history, wire_prompt, reply],
                logging_path=log.followup_llm_call_path,
            )
            responses.append(followup)
            step_messages = [
                *history,
                {"role": "user", "content": followup_prompt},
                {"role": "assistant", "content": followup.content or EMPTY_REPLY},
            ]
            log.write_followup_response(followup.content)

        # 4. Record the step in the log folder.
        log.write_trajectory(build_trajectory(step_messages, responses, log, self._atif_agent()))
        log.write_step_files(instruction, response.content, response.reasoning_content)

        # 5. Write the answer file to the sandbox: the follow-up reply if it
        #    has JSON, else the first reply (the verifier then gives 0 points).
        answer = responses[-1].content
        if lacks_json(answer, target):
            answer = response.content
        local_answer = log.write_answer(clean_reply(answer, target), target.suffix)
        await sandbox.upload_answer(environment, local_answer, target)
        await self._sync_logs(environment)

        self._report(context, responses, target, prompt["content"], n_earlier_parts)

    def _payload(
        self, history: list[dict], prompt: dict, instruction: str, image_paths: list[str]
    ) -> list[dict]:
        """The messages of the call: the system message, then the user messages.

        chat mode sends the whole history, so the earlier parts arrive as turns
        of a conversation. single_turn mode sends two messages, the system one
        and one user message with the earlier parts inside it.
        """
        if self.options.context_mode == "chat":
            return [*history, prompt]
        system = [message for message in history if message["role"] == "system"]
        return [
            *system,
            {"role": "user", "content": single_turn_content(history, instruction, image_paths)},
        ]

    async def _sync_logs(self, environment: BaseEnvironment) -> None:
        await sandbox.sync_logs(environment, self.logs_dir, self.environment_logs_dir)

    def _atif_agent(self) -> Agent:
        return Agent(name=self.name(), version=self.version(), model_name=self.model_name)

    def _build_llm(self) -> LiteLLM:
        # A method, so that tests can replace it with a fake LLM.
        return build_llm(
            model_name=self.model_name,
            connection=self.model_connection,
            api_format=self._model_api_format,
            skip_model_parsing=self.skip_model_parsing,
            extra_env=self._extra_env,
            temperature=self.options.temperature,
            reasoning_effort=self.options.reasoning_effort,
            llm_kwargs=self.options.llm_kwargs,
            strip_provider_prefix=self.options.strip_provider_prefix,
        )

    def _report(
        self,
        context: AgentContext,
        responses: list,
        target: PurePosixPath,
        content: Content,
        n_earlier_parts: int,
    ) -> None:
        """Put the token usage of all calls and the answer facts in the Harbor context.

        `responses[0]` is the first reply; a second response is the JSON follow-up.
        """
        response = responses[0]
        usage = total_usage(responses)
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
            "json_followup": len(responses) > 1,
            "context_mode": self.options.context_mode,
            "n_earlier_parts": n_earlier_parts,
        }
