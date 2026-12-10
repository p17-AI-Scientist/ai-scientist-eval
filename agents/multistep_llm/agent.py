"""MultistepLLMAgent: the Harbor agent. It wires the steps of one answer together."""

from pathlib import PurePosixPath
from typing import override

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
    shape_keys,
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


class MultistepLLMOptions(AgentOptions):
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
    max_json_followups: int = Field(
        default=3,
        ge=0,
        description=(
            "If the reply for a `.json` answer file has no JSON, or JSON without "
            "the top-level keys of the shape in the instruction, ask the model "
            "for the JSON only, at most this many times. 0: always one call per step."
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


class MultistepLLMAgent(BaseAgent):
    """One LLM call per step (plus follow-ups for a missing JSON answer) in a Harbor agent."""

    MODEL_CONNECTION = MODEL_CONNECTION
    capabilities = AgentCapabilities(base_url=True, reasoning_effort=True, resume=True)
    options_model = MultistepLLMOptions
    options: MultistepLLMOptions

    @staticmethod
    @override
    def name() -> str:
        return "multistep-llm"

    @override
    def version(self) -> str:
        return "0.6.0"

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
        `history`. A JSON follow-up call (see MultistepLLMOptions.max_json_followups)
        is never added to `history`, so later steps do not see it.
        """
        log = StepLog(self.logs_dir)
        log.clear_step_files()
        await self._sync_logs(environment)

        # 1. Build the prompt. Earlier steps can refer to images too: copy all of
        #    them, in case the log folder of this step does not have them.
        prompt = {"role": "user", "content": user_content(instruction, find_image_paths(instruction))}
        await sandbox.fetch_images(environment, image_paths_in([*history, prompt]), log)
        *wire_history, wire_prompt = to_wire(
            [*history, prompt],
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

        # 3. If the answer file must be JSON and the reply has none, ask again,
        #    at most max_json_followups times. The model often explains the
        #    answer and leaves out the JSON, or writes JSON with other keys,
        #    e.g. {"answer": "B"} in place of {"selected": ["B"]}; the verifier
        #    gives 0 points for both.
        target = answer_target(instruction, self.options.answer_path)
        shape = find_json_shape(instruction)
        keys = shape_keys(shape)
        responses = [response]
        step_messages = list(history)
        followup_prompt = json_followup_prompt(shape)
        answer = response.content
        for number in range(1, self.options.max_json_followups + 1):
            if not lacks_json(answer, target, keys):
                break
            # Every follow-up resends the same request: the first reply and the
            # follow-up message. The failed follow-up replies are left out, so
            # a broken reply does not become context for the next one.
            followup = await llm.call(
                prompt=followup_prompt,
                message_history=[*wire_history, wire_prompt, reply],
                logging_path=log.followup_llm_call_path(number),
            )
            responses.append(followup)
            step_messages += [
                {"role": "user", "content": followup_prompt},
                {"role": "assistant", "content": followup.content or EMPTY_REPLY},
            ]
            log.write_followup_response(number, followup.content)
            answer = followup.content

        # 4. Record the step in the log folder.
        log.write_trajectory(build_trajectory(step_messages, responses, log, self._atif_agent()))
        log.write_step_files(instruction, response.content, response.reasoning_content)

        # 5. Write the answer file to the sandbox: the last reply if it has
        #    JSON with the keys of the shape (the loop stops at the first such
        #    reply), else the first reply (the verifier then gives 0 points).
        if lacks_json(answer, target, keys):
            answer = response.content
        local_answer = log.write_answer(clean_reply(answer, target), target.suffix)
        await sandbox.upload_answer(environment, local_answer, target)
        await self._sync_logs(environment)

        self._report(context, responses, target, prompt["content"])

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
        self, context: AgentContext, responses: list, target: PurePosixPath, content: Content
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
            "n_json_followups": len(responses) - 1,
        }
