"""Check how bare-llm (Setup A) sends the earlier parts of a problem to the model.

bare-llm has two context modes (BareLLMOptions.context_mode):

- single_turn (default): a later part is one user message that holds the
  earlier questions, without their submit lines, and the current part. The
  model gets no reply of its own back.
- chat: the earlier parts arrive as user and assistant turns, as in multistep-llm.

The multistep-llm behaviour is checked in tests/test_multistep_llm.py.

Run: uv run python -m unittest tests.test_bare_llm
"""

import asyncio
import json
import shutil
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

from agents.bare_llm import BareLLMAgent
from agents.bare_llm.prompts import JSON_FOLLOWUP
from tests.test_multistep_llm import PNG, STEP_1, STEP_2, FakeEnvironment, FakeLLM


def reply(content):
    return SimpleNamespace(content=content, reasoning_content=None, usage=None, model_name=None)


class ScriptedLLM:
    """Returns the scripted replies in order. Records the messages of each call."""

    def __init__(self, replies):
        self.replies = list(replies)
        self.calls: list[list[dict]] = []

    async def call(self, prompt, message_history, logging_path):
        self.calls.append([*message_history, {"role": "user", "content": prompt}])
        return self.replies.pop(0)


class BareLLMContextTest(unittest.TestCase):
    def setUp(self):
        self.logs_dir = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.logs_dir)
        self.agent = BareLLMAgent(logs_dir=self.logs_dir, model_name="openai/test-model")
        self.llm = FakeLLM()
        self.agent._build_llm = lambda: self.llm
        self.env = FakeEnvironment({"/app/images/step-1-1.png": PNG})
        self.context = SimpleNamespace()

    def run_steps(self):
        asyncio.run(self.agent.run(STEP_1, self.env, self.context))
        asyncio.run(self.agent.resume(STEP_2, self.env, self.context))

    def later_text(self) -> str:
        return "\n".join(p["text"] for p in self.llm.calls[1][-1]["content"] if p.get("type") == "text")

    def test_later_step_sends_one_user_message(self):
        """single_turn mode: the call is the system message and one user message."""
        self.run_steps()
        self.assertEqual([m["role"] for m in self.llm.calls[1]], ["system", "user"])

    def test_later_step_sends_earlier_image_again(self):
        """The image of part 1 is sent again with part 2, inside the one user message."""
        self.run_steps()
        parts = self.llm.calls[1][-1]["content"]
        images = [p for p in parts if p.get("type") == "image_url"]
        self.assertEqual(len(images), 1)
        self.assertEqual(images[0]["image_url"]["url"][:22], "data:image/png;base64,")
        self.assertIn(STEP_2, parts[-1]["text"])

    def test_later_step_keeps_earlier_question_and_drops_its_submit_line(self):
        self.run_steps()
        text = self.later_text()
        self.assertIn("Which plot shows the RBF kernel?", text)  # the earlier question
        self.assertNotIn("/app/answers/1.json", text)  # but not its answer file
        self.assertIn("/app/answers/2.json", text)  # only the current one

    def test_later_step_omits_the_models_own_reply(self):
        """The reply of part 1 is state a harness would carry, so setup A leaves it out."""
        self.run_steps()
        self.assertNotIn("selected", json.dumps(self.llm.calls[1]))

    def test_chat_mode_sends_the_conversation(self):
        self.agent.options.context_mode = "chat"
        self.run_steps()
        self.assertEqual([m["role"] for m in self.llm.calls[1]], ["system", "user", "assistant", "user"])

    def test_later_step_prompt_excludes_followup(self):
        """The JSON follow-up question and its reply never reach a later step."""
        self.llm = ScriptedLLM([reply("A"), reply('{"selected": ["A"]}'), reply('{"selected": ["B"]}')])
        self.run_steps()
        self.assertEqual(len(self.llm.calls), 3)
        third = self.llm.calls[2]
        self.assertEqual([m["role"] for m in third], ["system", "user"])
        sent = json.dumps(third)
        self.assertNotIn(JSON_FOLLOWUP, sent)
        self.assertNotIn("selected", sent)  # the model's own replies stay out
        self.assertIn("Which plot shows the RBF kernel?", sent)  # the earlier question is in


if __name__ == "__main__":
    unittest.main()
