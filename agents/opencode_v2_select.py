"""opencode-v2 that carries only the earlier exam parts a selector judged relevant.

Setup B/C/D resume the whole opencode session at each part, carrying ~27.8k
chars per step of which ~26.9k is tool output. D2
(d-context-reset-gptoss-hard-v1) severed that carry entirely and the score did
not move: 15 clean tasks, mean -0.034, SE 0.052, and the step-level read on the
34 questions at position >= 2 gave -0.058, SE 0.071. So the full transcript is
very largely dead weight.

One task dissented. DDCA-fs23-p7 went 1.0/0.4/0.4/1.0 under resume and
1.0/0.0/0.0/0.0 under the reset: position 1 identical, everything downstream
to zero. That is the signature of genuine dependence on earlier parts, and it
is the named target of this arm. The claim under test is that a selector can
keep DDCA-p7 intact while dropping the dead weight everywhere else.

Mechanism, at each part:

  1. The agent writes its own instruction to agent/instruction.md. Harbor does
     not persist the instruction for opencode agents, so later parts can only
     recover earlier question text if each part saves it. Nothing else in
     AgentContext carries prior-step data - it is accounting only.
  2. Earlier parts are the sibling step directories that already hold an
     instruction.md, ordered by creation time. Only parts that already ran
     exist, so this is exactly the set of predecessors.
  3. Earlier answers are read from /app/answers in the container. /app persists
     across steps - settled by probe on the 7-step applied_cryptography-fs20-p1
     under resume_trajectory: false - so the answers are on disk regardless.
  4. One selector call per part names which earlier parts are needed.
  5. Only the selected parts are injected, question text and answer together.

WHY QUESTION TEXT AND ANSWERS TOGETHER. The answers were already on disk during
D2 and the model essentially never read them - 1 of 170 multi-step harness
steps ever mentions an earlier answer file. So answers alone demonstrably did
not save DDCA-p7. Injecting both gives the arm its best chance at the target;
the cost is that a recovery will not say which half mattered. A question-text-
only variant splits that, and is worth running only if p7 recovers here.

SELECTOR FAILURE FAILS TOWARD MORE CONTEXT. If the selector cannot be reached,
every earlier part is injected rather than none. Losing context is what produces
zeros; a selector outage should degrade toward D1, not toward D2. Recorded as
fallback: "all" so the rate is measurable.

Extends OpenCodeV2Image so the figure descriptions are unchanged from D1 and
only the context handling differs. Run with resume_trajectory: false - the
injected parts replace the session carry rather than adding to it.

    import_path: agents.opencode_v2_select:OpenCodeV2Select
    resume_trajectory: false
    kwargs:
      selector_model: RCP-AIaaS/openai/gpt-oss-120b
      selector_base_url: https://api.swissai.svc.cscs.ch/v1
      vision_model: RCP-AIaaS/Qwen/Qwen3.6-35B-A3B
      vision_base_url: https://api.swissai.svc.cscs.ch/v1

Writes agent/select_tool.json: step name, how many earlier parts existed, which
were selected, injected character counts, selector token usage and any
fallback. Ids and counts only - no question text, no answer text.
"""

from __future__ import annotations

import asyncio
import base64
import json
import os
import random
import re
import shlex
from pathlib import Path

import httpx
from harbor.environments.base import BaseEnvironment
from harbor.models.agent.context import AgentContext

from .bare_llm.messages import find_answer_path
from .opencode_v2_image import OpenCodeV2Image, OpenCodeV2ImageOptions

# Earlier parts are passed through the container filesystem, not the host log
# directory. Harbor hands each step a fresh logs_dir and relocates it under
# steps/<name>/agent only after the step finishes, so during a run the sibling
# steps are not visible and self.logs_dir.parent.name is the trial name, not the
# step name. /app does persist across steps - settled by probe on the 7-step
# applied_cryptography-fs20-p1 under resume_trajectory: false, where a marker
# written at part A survived to part G.
PART_DIR = "/app/.parts"

HEADING = (
    "# Earlier parts of this exam question\n\n"
    "This question has earlier parts, already answered. The parts below were "
    "judged relevant to the part you are answering now. Each gives that part's "
    "question and the answer that was submitted for it. The problem setup they "
    "establish applies to your part too. Earlier parts not shown were judged "
    "irrelevant; do not assume they did not exist."
)

SELECT = (
    "You are given the parts of a multi-part university exam question. Decide "
    "which earlier parts a solver needs in order to answer the current part.\n\n"
    "Include an earlier part when the current part depends on it: it defines "
    "the setting, notation, variables, data or assumptions the current part "
    "uses; the current part refers to it; or the current part builds on its "
    "result. Exclude a part that is merely adjacent. Err toward including a "
    "part you are unsure about - a missing dependency makes the question "
    "unanswerable, while a spare part only costs length.\n\n"
    'Reply with JSON only, no other text: {"needed": ["<id>", ...]}. Use the '
    "exact ids given. An empty list is valid if the current part is "
    "self-contained."
)


class OpenCodeV2SelectOptions(OpenCodeV2ImageOptions):
    selector_model: str | None = None
    selector_base_url: str | None = None
    selector_api_key_name: str = "KEY"
    selector_timeout_sec: float = 180.0
    selector_max_tokens: int = 2048
    selector_max_attempts: int = 5
    selector_retry_base_sec: float = 5.0
    selector_retry_max_sec: float = 120.0
    # Earlier question text is truncated for the selector call only; a selected
    # part is always injected in full.
    selector_excerpt_chars: int = 4000


class OpenCodeV2Select(OpenCodeV2Image):
    options_model = OpenCodeV2SelectOptions
    options: OpenCodeV2SelectOptions

    @staticmethod
    def name() -> str:
        return "opencode-v2-select"

    # ---------------------------------------------------------------- earlier

    async def _sh(self, environment: BaseEnvironment, command: str) -> str:
        result = await environment.exec(command, user=environment.default_user)
        return (result.stdout or "").strip()

    async def _earlier_parts(self, environment: BaseEnvironment) -> list[dict]:
        """Records of the parts that already ran, in the order they ran."""
        listing = await self._sh(
            environment, f"ls -1 {PART_DIR}/*.json 2>/dev/null | sort || true"
        )
        parts: list[dict] = []
        for path in listing.splitlines():
            path = path.strip()
            if not path:
                continue
            raw = await self._sh(environment, f"cat {shlex.quote(path)} 2>/dev/null || true")
            if not raw:
                continue
            try:
                record = json.loads(raw)
            except json.JSONDecodeError:
                self.logger.warning("unreadable part record at %s", path)
                continue
            if record.get("question"):
                parts.append(record)
        parts.sort(key=lambda r: r.get("index", 0))
        return parts

    async def _save_part(self, environment: BaseEnvironment, index: int,
                         question: str, answer_path: str | None) -> None:
        """Persist this part's raw question where later parts can read it."""
        record = json.dumps(
            {"index": index, "question": question, "answer_path": answer_path}
        )
        blob = base64.b64encode(record.encode("utf-8")).decode("ascii")
        target = f"{PART_DIR}/{index:03d}.json"
        # base64 so no amount of quoting or newlines in the question can break
        # the shell command or corrupt the record.
        await self._sh(
            environment,
            f"mkdir -p {PART_DIR} && printf '%s' {shlex.quote(blob)} | base64 -d > {shlex.quote(target)}",
        )

    async def _answer_for(self, environment: BaseEnvironment, record: dict) -> str:
        path = record.get("answer_path")
        if not path:
            return ""
        return await self._sh(environment, f"cat {shlex.quote(path)} 2>/dev/null || true")

    # --------------------------------------------------------------- selector

    async def _select(self, current: str, earlier: list[dict]) -> tuple[list[str], dict]:
        cap = max(200, self.options.selector_excerpt_chars)
        ids = [str(r["index"]) for r in earlier]
        parts = "\n\n".join(
            f'### Earlier part id: {r["index"]}\n\n{r["question"][:cap]}' for r in earlier
        )
        prompt = (
            f"{SELECT}\n\n## Earlier parts\n\n{parts}\n\n"
            f"## The current part\n\n{current[:cap]}\n\n"
            f"Ids available: {ids}"
        )
        body = await self._chat(prompt)
        text = (body["choices"][0]["message"].get("content") or "").strip()
        return self._parse_ids(text, ids), (body.get("usage") or {})

    @staticmethod
    def _parse_ids(text: str, valid: list[str]) -> list[str]:
        """Pull the id list out of the reply, tolerating fenced or prefixed JSON."""
        candidates: list[str] = []
        match = re.search(r'\{.*"needed".*\}', text, re.S)
        if match:
            try:
                parsed = json.loads(match.group(0))
                raw = parsed.get("needed")
                if isinstance(raw, list):
                    candidates = [str(x) for x in raw]
            except json.JSONDecodeError:
                candidates = []
        if not candidates:
            # No parsable JSON: treat any bare id mention as a selection rather
            # than silently selecting nothing.
            candidates = [step for step in valid if re.search(rf'\b{re.escape(step)}\b', text)]
        seen: list[str] = []
        for step in valid:  # keep exam order, drop duplicates and invented ids
            if step in candidates and step not in seen:
                seen.append(step)
        return seen

    async def _chat(self, prompt: str) -> dict:
        last: Exception | None = None
        attempts = max(1, self.options.selector_max_attempts)
        for attempt in range(1, attempts + 1):
            response = None
            try:
                return await self._chat_once(prompt)
            except httpx.HTTPStatusError as error:
                if error.response.status_code != 429 and error.response.status_code < 500:
                    raise
                last, response = error, error.response
            except (httpx.TransportError, KeyError, ValueError) as error:
                last, response = error, None
            if attempt >= attempts:
                break
            wait = self._retry_wait(attempt, response)
            self.logger.warning(
                "selector attempt %d/%d failed (%s); retrying in %.1fs",
                attempt, attempts, type(last).__name__, wait,
            )
            await asyncio.sleep(wait)
        assert last is not None
        raise last

    async def _chat_once(self, prompt: str) -> dict:
        key = os.environ.get(self.options.selector_api_key_name or "KEY", "")
        base = (self.options.selector_base_url or "").rstrip("/")
        payload = {
            "model": self.options.selector_model,
            "max_tokens": self.options.selector_max_tokens,
            "messages": [{"role": "user", "content": prompt}],
        }
        async with httpx.AsyncClient(timeout=self.options.selector_timeout_sec) as client:
            response = await client.post(
                f"{base}/chat/completions",
                json=payload,
                headers={"Authorization": f"Bearer {key}"},
            )
            response.raise_for_status()
            return response.json()

    # -------------------------------------------------------------------- run

    async def run(self, instruction: str, environment: BaseEnvironment, context: AgentContext) -> None:
        # Not decorated with @with_prompt_template: the grandparent's run() is,
        # so appending here places the injected parts inside {{ instruction }}
        # and the template renders exactly once.
        original = instruction  # the question as posed, before anything is appended
        # The answer-file guarantee must resolve the path from this, not from the
        # instruction with earlier parts appended: those parts name their own
        # answer files and would win the "last match" rule.
        self._answer_source = original
        record: dict = {"selector_model": self.options.selector_model}

        earlier = await self._earlier_parts(environment)
        record["n_earlier"] = len(earlier)
        record["earlier_ids"] = [str(r["index"]) for r in earlier]
        index = (max((r.get("index", 0) for r in earlier), default=0)) + 1
        record["index"] = index

        if earlier:
            try:
                chosen, usage = await self._select(original, earlier)
                record["usage"] = usage
                record["fallback"] = None
            except Exception as error:
                # Fail toward more context, not less: see module docstring.
                chosen = [str(r["index"]) for r in earlier]
                record["fallback"] = "all"
                record["selector_error"] = f"{type(error).__name__}: {error}"
                self.logger.warning(
                    "selector failed, injecting all earlier parts: %s", record["selector_error"]
                )
            record["selected_ids"] = chosen

            sections = []
            answers_found = []
            for part in earlier:
                part_id = str(part["index"])
                if part_id not in chosen:
                    continue
                block = f'## Earlier part {part_id}\n\n{part["question"]}'
                answer = await self._answer_for(environment, part)
                if answer.strip():
                    answers_found.append(part_id)
                    block += f"\n\n### Answer submitted for part {part_id}\n\n{answer}"
                sections.append(block)
            record["answers_found"] = answers_found
            record["n_injected"] = len(sections)
            record["injected_chars"] = sum(len(x) for x in sections)
            if sections:
                body = HEADING + "\n\n" + "\n\n".join(sections)
                (Path(self.logs_dir) / "earlier-parts.md").write_text(body + "\n", encoding="utf-8")
                instruction = f"{instruction}\n\n{body}"
        else:
            record.update(selected_ids=[], n_injected=0, injected_chars=0,
                          answers_found=[], fallback=None)

        # Persist this part's raw question for the parts that follow. Written
        # after the scan so the current part is never its own predecessor.
        answer_path = find_answer_path(original)
        record["answer_path_found"] = bool(answer_path)
        await self._save_part(environment, index, original, answer_path)

        record["instruction_chars"] = len(instruction)
        (Path(self.logs_dir) / "select_tool.json").write_text(
            json.dumps(record, indent=2) + "\n", encoding="utf-8"
        )
        await super().run(instruction, environment, context)
