"""Check that multistep-llm reads its system prompt from the file that the config names.

Run: uv run python -m unittest discover tests
"""

import asyncio
import shutil
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

from agents.multistep_llm import MultistepLLMAgent
from agents.multistep_llm.prompts import DEFAULT_SYSTEM_PROMPT_PATH, read_system_prompt
from tests.test_multistep_llm import STEP_2, FakeEnvironment, FakeLLM

ROOT = Path(__file__).resolve().parents[1]


class SystemPromptTest(unittest.TestCase):
    def setUp(self):
        self.dir = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.dir)

    def system_message(self, **options) -> str:
        """The system message of the first model call of one step."""
        agent = MultistepLLMAgent(logs_dir=self.dir, model_name="openai/test-model", **options)
        llm = FakeLLM()
        agent._build_llm = lambda: llm
        asyncio.run(agent.run(STEP_2, FakeEnvironment({}), SimpleNamespace()))
        self.assertEqual(llm.calls[0][0]["role"], "system")
        return llm.calls[0][0]["content"]

    def test_file_from_the_config_is_sent(self):
        path = self.dir / "prompt.md"
        path.write_text("\nAnswer briefly.\n\n")
        self.assertEqual(self.system_message(system_prompt_path=str(path)), "Answer briefly.")

    def test_default_is_the_v0_file(self):
        self.assertEqual(DEFAULT_SYSTEM_PROMPT_PATH, ROOT / "configs/prompts/bare_llm_prompt_setup_a.md")
        self.assertEqual(self.system_message(), read_system_prompt(DEFAULT_SYSTEM_PROMPT_PATH))
        self.assertTrue(self.system_message().startswith("You answer exam questions."))

    def test_missing_file_fails_before_the_model_call(self):
        with self.assertRaises(FileNotFoundError):
            self.system_message(system_prompt_path=str(self.dir / "missing.md"))

    def test_empty_file_fails(self):
        path = self.dir / "empty.md"
        path.write_text(" \n")
        with self.assertRaisesRegex(ValueError, "empty"):
            read_system_prompt(path)


if __name__ == "__main__":
    unittest.main()
