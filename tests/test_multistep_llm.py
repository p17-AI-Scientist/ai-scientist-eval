"""Check that multistep-llm sends the figures of an instruction to the model as images.

Run: uv run python -m unittest discover tests
"""

import asyncio
import base64
import json
import shutil
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

from agents.multistep_llm import MultistepLLMAgent, find_image_paths

PNG = b"\x89PNG\r\n\x1a\nfake image data"
STEP_1 = (
    "Which plot shows the RBF kernel?\n\nFigures: `/app/images/step-1-1.png`\n\n"
    "Write your answer to `/app/answers/1.json`."
)
STEP_2 = "Which plot shows the linear kernel?\n\nWrite your answer to `/app/answers/2.json`."


class FakeEnvironment:
    """A sandbox with one image. Records the uploaded answer files."""

    def __init__(self, files: dict[str, bytes]):
        self.files = files
        self.uploads: dict[str, str] = {}

    def is_path_mounted(self, *_):
        return True

    async def download_file(self, source_path, target_path):
        if source_path not in self.files:
            raise FileNotFoundError(source_path)
        Path(target_path).write_bytes(self.files[source_path])

    async def exec(self, command, **_):
        return SimpleNamespace(return_code=0, stdout="", stderr="")

    async def upload_file(self, source_path, target_path):
        self.uploads[target_path] = Path(source_path).read_text()


class FakeLLM:
    """Records the messages of each call. Replies with one JSON answer."""

    def __init__(self):
        self.calls: list[list[dict]] = []

    async def call(self, prompt, message_history, logging_path):
        self.calls.append([*message_history, {"role": "user", "content": prompt}])
        return SimpleNamespace(
            content='{"selected": ["A"]}', reasoning_content=None, usage=None, model_name=None
        )


class MultistepLLMImageTest(unittest.TestCase):
    def setUp(self):
        self.logs_dir = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.logs_dir)
        self.agent = MultistepLLMAgent(logs_dir=self.logs_dir, model_name="openai/test-model")
        self.llm = FakeLLM()
        self.agent._build_llm = lambda: self.llm
        self.env = FakeEnvironment({"/app/images/step-1-1.png": PNG})
        self.context = SimpleNamespace()

    def run_steps(self):
        asyncio.run(self.agent.run(STEP_1, self.env, self.context))
        asyncio.run(self.agent.resume(STEP_2, self.env, self.context))

    def test_find_image_paths(self):
        self.assertEqual(find_image_paths(STEP_1), ["/app/images/step-1-1.png"])
        self.assertEqual(find_image_paths(STEP_2), [])

    def test_image_is_sent_as_data_url(self):
        self.run_steps()
        first_user = self.llm.calls[0][-1]["content"]
        self.assertEqual(first_user[0], {"type": "text", "text": STEP_1})
        url = first_user[1]["image_url"]["url"]
        self.assertEqual(url, "data:image/png;base64," + base64.b64encode(PNG).decode())
        self.assertEqual(self.env.uploads["/app/answers/1.json"], '{"selected": ["A"]}\n')

    def test_later_step_sends_earlier_image_again(self):
        """The image of part 1 is sent again with part 2, inside the one user message."""
        self.run_steps()
        parts = self.llm.calls[1][-1]["content"]
        images = [p for p in parts if p.get("type") == "image_url"]
        self.assertEqual(len(images), 1)
        self.assertEqual(images[0]["image_url"]["url"][:22], "data:image/png;base64,")
        self.assertIn(STEP_2, parts[-1]["text"])

    def test_later_step_sends_one_user_message(self):
        """single_turn mode: the call is the system message and one user message."""
        self.run_steps()
        self.assertEqual([m["role"] for m in self.llm.calls[1]], ["system", "user"])

    def test_later_step_keeps_earlier_question_and_drops_its_submit_line(self):
        self.run_steps()
        text = "\n".join(
            p["text"] for p in self.llm.calls[1][-1]["content"] if p.get("type") == "text"
        )
        self.assertIn("Which plot shows the RBF kernel?", text)  # the earlier question
        self.assertNotIn("/app/answers/1.json", text)  # but not its answer file
        self.assertIn("/app/answers/2.json", text)  # only the current one

    def test_later_step_omits_the_models_own_reply(self):
        """The reply of part 1 is state a harness would carry, so setup A leaves it out."""
        self.run_steps()
        self.assertNotIn('{"selected": ["A"]}', json.dumps(self.llm.calls[1]))

    def test_chat_mode_still_sends_the_conversation(self):
        self.agent.options.context_mode = "chat"
        self.run_steps()
        self.assertEqual(
            [m["role"] for m in self.llm.calls[1]], ["system", "user", "assistant", "user"]
        )

    def test_history_keeps_path_not_data(self):
        self.run_steps()
        history = json.loads((self.logs_dir / "messages.json").read_text())
        self.assertEqual(
            history[1]["content"][1], {"type": "image_url", "image_url": {"url": "/app/images/step-1-1.png"}}
        )
        self.assertTrue((self.logs_dir / "images/images/step-1-1.png").exists())
        trajectory = json.loads((self.logs_dir / "trajectory.json").read_text())
        image = trajectory["steps"][1]["message"][1]
        self.assertEqual(image["source"]["path"], "images/images/step-1-1.png")

    def test_missing_image_fails_the_step(self):
        self.env.files.clear()
        with self.assertRaisesRegex(RuntimeError, "cannot read image"):
            asyncio.run(self.agent.run(STEP_1, self.env, self.context))
        self.assertEqual(self.llm.calls, [])


if __name__ == "__main__":
    unittest.main()
