"""opencode-v2 with every figure of the question described in words first.

gpt-oss-120b and Mistral-Small-3.2 cannot use the figures. In Setup A each
figure reaches the API as an image_url part of the user message - verified in
the request payloads - and both models still score near zero on the questions
that need one, while Qwen3.6-35B, handed the same bytes, scores 1.000:

    dev-hard figure task        gpt-oss  Mistral  Qwen3.6
    IML-fs20-p18                  0.00     0.00     1.00
    IML-fs20-p19                  0.00     0.00     1.00
    IML-fs20-p4                   0.00     0.00     1.00
    IML-fs20-p20                  1.00     0.00     1.00
    DDCA-fs23-p3                  0.00     0.00     0.00

So three dev-hard tasks are answerable by a model that can see and are zero for
one that cannot. That is a perception gap, not a reasoning gap, and no prompt
or procedure can close it: this agent adds the missing capability instead.

Before the agent starts, each `/app/images/...` path in the instruction is
downloaded, described by `vision_model`, and the descriptions are appended to
the instruction. The description is unconditional rather than a tool the agent
may call, because the failure being measured is precisely that these models do
nothing with figures they are given; a tool would add a second failure mode on
top of the one under test.

    import_path: agents.opencode_v2_image:OpenCodeV2Image
    kwargs:
      vision_model: RCP-AIaaS/Qwen/Qwen3.6-35B-A3B
      vision_base_url: https://api.swissai.svc.cscs.ch/v1

This makes the arm a two-model system: one model sees, another answers. That is
a harness capability, not a property of the model under test, and any result
has to be reported as such.

Writes agent/image_tool.json: per figure the path, byte size, description
length and token usage, so the mechanism is measurable without reading a
description. The descriptions themselves go to agent/figure-descriptions.md.
DDCA-fs23-p3 is expected not to move: Qwen reads it and still fails, so it is
not perception-limited.
"""

import asyncio
import base64
import json
import os
import random

import httpx
import shlex
from harbor.agents.installed.base import NonZeroAgentExitCodeError
from harbor.agents.installed.opencode_v2 import OpenCodeV2, OpenCodeV2Options
from harbor.environments.base import BaseEnvironment
from harbor.models.agent.context import AgentContext

from .bare_llm.messages import find_image_paths, image_media_type
from .opencode_v2_answer_file import REMINDER, answer_path_of

HEADING = (
    "# The figures of this question\n\n"
    "Each figure the question refers to, described in words. The descriptions "
    "stand in for the images themselves. Treat them as part of the question."
)

DESCRIBE = (
    "This is a figure from a university computer science exam question. Describe it "
    "completely enough that someone who cannot see it could answer a question about "
    "it. State the figure type; every axis with its label, scale and range; every "
    "data series, curve, bar, point, node, edge, state, signal or table cell with "
    "its value or coordinates; every label, legend entry and annotation; and any "
    "text in the image, verbatim. Do not solve or comment on the exam question. "
    "Describe only what the image shows."
)


class OpenCodeV2ImageOptions(OpenCodeV2Options):
    vision_model: str | None = None
    vision_base_url: str | None = None
    vision_api_key_name: str = "KEY"
    vision_timeout_sec: float = 180.0
    vision_max_tokens: int = 8192
    # The endpoint rate-limits when several trials describe figures at once:
    # two figures were lost to HTTP 429 in d-image-gptoss-hard-v2 and one more
    # in d-context-reset-gptoss-hard-v1, each costing the task its whole score.
    vision_max_attempts: int = 5
    vision_retry_base_sec: float = 5.0
    vision_retry_max_sec: float = 120.0


class OpenCodeV2Image(OpenCodeV2):
    options_model = OpenCodeV2ImageOptions
    options: OpenCodeV2ImageOptions

    @staticmethod
    def name() -> str:
        return "opencode-v2-image"

    async def _fetch(self, environment: BaseEnvironment, path: str) -> bytes:
        local = self.logs_dir / "images" / os.path.basename(path)
        local.parent.mkdir(parents=True, exist_ok=True)
        await environment.download_file(source_path=path, target_path=local)
        if not local.is_file() or local.stat().st_size == 0:
            raise RuntimeError(f"no data for {path}")
        return local.read_bytes()

    def _retry_wait(self, attempt: int, response: httpx.Response | None) -> float:
        """Seconds to wait before attempt+1, honouring Retry-After when sent."""
        if response is not None:
            header = response.headers.get("retry-after")
            if header:
                try:
                    return min(float(header), self.options.vision_retry_max_sec)
                except ValueError:
                    pass
        backoff = self.options.vision_retry_base_sec * (2 ** (attempt - 1))
        backoff = min(backoff, self.options.vision_retry_max_sec)
        # Full jitter, so concurrent trials do not retry in lockstep and
        # reproduce the burst that caused the rate limit.
        return random.uniform(0.0, backoff)

    async def _describe(self, path: str, data: bytes) -> tuple[str, dict]:
        """Describe one figure, retrying rate limits and transient failures.

        A lost description is not a degraded answer but a zero: the model is
        blind without it. So this retries rather than falling through, and
        raises only once the attempts are spent.
        """
        last: Exception | None = None
        for attempt in range(1, max(1, self.options.vision_max_attempts) + 1):
            try:
                return await self._describe_once(path, data)
            except httpx.HTTPStatusError as error:
                status = error.response.status_code
                if status != 429 and status < 500:
                    raise
                last, response = error, error.response
            except (httpx.TransportError, RuntimeError) as error:
                last, response = error, None
            if attempt >= max(1, self.options.vision_max_attempts):
                break
            wait = self._retry_wait(attempt, response)
            self.logger.warning(
                "figure description attempt %d/%d failed for %s (%s); retrying in %.1fs",
                attempt,
                self.options.vision_max_attempts,
                path,
                type(last).__name__,
                wait,
            )
            await asyncio.sleep(wait)
        assert last is not None
        raise last

    async def _describe_once(self, path: str, data: bytes) -> tuple[str, dict]:
        key = os.environ.get(self.options.vision_api_key_name or "KEY", "")
        uri = f"data:{image_media_type(path)};base64,{base64.b64encode(data).decode()}"
        payload = {
            "model": self.options.vision_model,
            "max_tokens": self.options.vision_max_tokens,
            "messages": [
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": DESCRIBE},
                        {"type": "image_url", "image_url": {"url": uri}},
                    ],
                }
            ],
        }
        base = (self.options.vision_base_url or "").rstrip("/")
        async with httpx.AsyncClient(timeout=self.options.vision_timeout_sec) as client:
            response = await client.post(
                f"{base}/chat/completions",
                json=payload,
                headers={"Authorization": f"Bearer {key}"},
            )
            response.raise_for_status()
            body = response.json()
        text = (body["choices"][0]["message"].get("content") or "").strip()
        if not text:
            raise RuntimeError(f"empty description for {path}")
        return text, body.get("usage") or {}

    # ---------------------------------------------------- answer-file guarantee

    async def _has_answer(self, environment: BaseEnvironment, path: str) -> bool:
        """True when `path` exists and is not empty."""
        result = await environment.exec(
            f"test -s {shlex.quote(path)}", user=environment.default_user
        )
        return result.return_code == 0

    async def _run_guaranteed(
        self,
        instruction: str,
        environment: BaseEnvironment,
        context: AgentContext,
    ) -> None:
        """Run opencode, then make sure the answer file actually exists.

        gpt-oss fails to submit on roughly 8% of steps and every such step
        scores exactly 0.000, indistinguishable in a score table from a wrong
        answer. Measured across the four gpt-oss D jobs: 19 of 300 steps, in two
        modes. Eleven made ZERO tool calls - answering in chat, several asserting
        the file had been saved while the reasoning said no tool was needed. The
        other eight called tools 1-6 times and still wrote nothing, losing a
        fight with JSON escaping of LaTeX backslashes. Zero tool calls predicts
        failure perfectly: 0 of the 281 successful steps made none.

        The remedy is the one in agents/opencode_v2_answer_file.py, the only
        intervention in this repo with a clean controlled result: on dev-hard,
        same job and model, no-answer went 9.6% (5/52) to 0.0% (0/52) and the
        task-mean 0.594 to 0.618. That agent predates the settled setup and was
        not carried forward, so D1, D2 and D4 all inherited this agent instead
        and carried the ~8% random-zero rate throughout.
        """
        # Derive the answer path from the question AS POSED, never from the
        # augmented instruction. Subclasses append material that contains other
        # /app/answers/... paths - the selector injects earlier parts, and those
        # parts name their own answer files - and answer_path_of takes the LAST
        # match, so the augmented text resolves to a PREVIOUS part's file. That
        # file exists, so the check passes, the reminder never fires and the
        # guarantee is silently inert. Measured on d-select-hard-all-v2 before
        # this fix: 66 of 101 steps resolved to the wrong file, every one of
        # them a step with at least one earlier part injected, while all 20
        # steps with nothing injected resolved correctly.
        source = getattr(self, "_answer_source", None) or instruction
        self._answer_source = None
        path = answer_path_of(source)
        error = None
        try:
            await super().run(instruction, environment, context)
        except NonZeroAgentExitCodeError as exc:  # opencode's harmless EPIPE lands here too
            error = exc

        record = {"answer_path": path, "reminded": False, "answer_after": None}
        if path is not None and not await self._has_answer(environment, path):
            record["reminded"] = True
            # The logs live in the container until the trial ends, so join them
            # there: the second `opencode run` would overwrite the first log.
            log = shlex.quote((self.environment_logs_dir / self._OUTPUT_FILENAME).as_posix())
            first = shlex.quote((self.environment_logs_dir / "opencode-v2-first.txt").as_posix())
            await environment.exec(
                f"cp {log} {first} 2>/dev/null || : > {first}", user=environment.default_user
            )
            self._resume = True  # same session: --session <id>, else --continue
            try:
                await super().run(REMINDER.format(path=path), environment, context)
            except NonZeroAgentExitCodeError as exc:
                error = error or exc
            finally:
                self._resume = False
                await environment.exec(
                    f"cat {first} {log} > {log}.joined && mv {log}.joined {log}",
                    user=environment.default_user,
                )
            record["answer_after"] = await self._has_answer(environment, path)
        (self.logs_dir / "answer_file.json").write_text(
            json.dumps(record) + "\n", encoding="utf-8"
        )
        if error is not None:
            raise error

    async def run(
        self, instruction: str, environment: BaseEnvironment, context: AgentContext
    ) -> None:
        # Deliberately not decorated with @with_prompt_template: the parent's
        # run() is, so appending to the raw instruction here puts the figure
        # descriptions inside {{ instruction }} and renders the template once.
        # Remember the question as posed, unless a subclass already did.
        if getattr(self, "_answer_source", None) is None:
            self._answer_source = instruction
        paths = find_image_paths(instruction)
        record: dict = {"vision_model": self.options.vision_model, "images": []}
        sections: list[str] = []
        for index, path in enumerate(paths, 1):
            entry: dict = {"path": path, "error": None}
            try:
                data = await self._fetch(environment, path)
                entry["bytes"] = len(data)
                text, usage = await self._describe(path, data)
                entry["description_chars"] = len(text)
                entry["usage"] = usage
                sections.append(f"## Figure {index}: `{path}`\n\n{text}")
            except Exception as error:  # a figure we cannot describe must not kill the trial
                entry["error"] = f"{type(error).__name__}: {error}"
                self.logger.warning("figure description failed for %s: %s", path, entry["error"])
            record["images"].append(entry)

        if sections:
            body = HEADING + "\n\n" + "\n\n".join(sections)
            (self.logs_dir / "figure-descriptions.md").write_text(body + "\n", encoding="utf-8")
            instruction = f"{instruction}\n\n{body}"
        record["described"] = len(sections)
        record["instruction_chars"] = len(instruction)
        (self.logs_dir / "image_tool.json").write_text(
            json.dumps(record, indent=2) + "\n", encoding="utf-8"
        )

        await self._run_guaranteed(instruction, environment, context)
