"""Check the JSON follow-up request of multistep-llm (spec: JSON follow-up, items 1-8).

When the answer file is `.json` and the first reply has no JSON, or JSON without
the top-level keys of the shape that the instruction shows, the agent asks the
model again for JSON, at most max_json_followups times (default 3). The test IDs in the comments (FU-1 .. FU-8) refer
to the numbered items of the spec.

Run: .venv/bin/python -m unittest tests.test_json_followup
"""

import asyncio
import json
import shutil
import tempfile
import unittest
from pathlib import Path, PurePosixPath
from types import SimpleNamespace

from agents.multistep_llm import MultistepLLMAgent, prompts
from agents.multistep_llm import messages as multistep_messages
from agents.multistep_llm.messages import clean_reply, find_json
from tests.test_multistep_llm import FakeEnvironment

# getattr: a missing constant fails only the follow-up tests, not the module.
JSON_FOLLOWUP = getattr(prompts, "JSON_FOLLOWUP", None)


def find_json_shape(instruction):
    """Calls the function under test. A missing function fails only the shape tests."""
    return multistep_messages.find_json_shape(instruction)


def json_followup_prompt(shape):
    """Calls the function under test. A missing function fails only the shape tests."""
    return prompts.json_followup_prompt(shape)


def shape_keys(shape):
    """Calls the function under test. A missing function fails only the key tests."""
    return multistep_messages.shape_keys(shape)


def lacks_json(content, target, keys=frozenset()):
    """Calls the function under test with the required top-level `keys`."""
    return multistep_messages.lacks_json(content, PurePosixPath(target), keys)

JSON_PATH = "/app/answers/1.json"
STEP_1 = f"Which kernel is smooth? Options A, B.\n\nWrite your answer to `{JSON_PATH}`."
STEP_1_MD = "Explain the RBF kernel.\n\nWrite your answer to `/app/answers/1.md`."
STEP_2 = "Which kernel is linear?\n\nWrite your answer to `/app/answers/2.json`."

VALID_JSON = '{"selected": ["A"]}'
# Valid JSON, but not the key of SHAPE (gemma-4-31B-it reply, setup-a-mutlistep-train).
WRONG_KEY_JSON = '{"answer": "B"}'
PROSE_FENCE = 'The answer is A.\n```json\n{"selected": ["A"]}\n```'
LABEL = "A"
EMPTY = ""
LATEX = r"The kernel is $k(x, y) = \exp(-\gamma \|x - y\|^2)$, so A."
NO_JSON_REPLIES = {"label": LABEL, "empty": EMPTY, "latex": LATEX}

SHAPE = '{"selected": ["<label>"]}'
STEP_SHAPE = (
    f"Which kernel is smooth? Options A, B.\n\nWrite your answer to `{JSON_PATH}` as a JSON object"
    " that lists the labels of the options you select, in this shape:\n\n"
    f"```json\n{SHAPE}\n```\n\nOnly this file is graded."
)


def usage(prompt, completion, cache=0, cost=0.0):
    return SimpleNamespace(
        prompt_tokens=prompt, completion_tokens=completion, cache_tokens=cache, cost_usd=cost
    )


def reply(content, use=None):
    return SimpleNamespace(content=content, reasoning_content=None, usage=use, model_name=None)


class ScriptedLLM:
    """Returns the scripted replies in order. Records the arguments of each call."""

    def __init__(self, replies):
        self.replies = list(replies)
        self.calls: list[SimpleNamespace] = []

    async def call(self, prompt, message_history, logging_path):
        self.calls.append(
            SimpleNamespace(
                prompt=prompt, message_history=list(message_history), logging_path=Path(logging_path)
            )
        )
        if not self.replies:
            raise AssertionError("unexpected extra LLM call")
        return self.replies.pop(0)


class JsonFollowupTest(unittest.TestCase):
    def setUp(self):
        self.logs_dir = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.logs_dir)
        self.env = FakeEnvironment({})
        self.context = SimpleNamespace()

    def make_agent(self, replies, **options):
        agent = MultistepLLMAgent(logs_dir=self.logs_dir, model_name="openai/test-model", **options)
        self.llm = ScriptedLLM(replies)
        agent._build_llm = lambda: self.llm
        return agent

    def run_step(self, replies, instruction=STEP_1, **options):
        agent = self.make_agent(replies, **options)
        asyncio.run(agent.run(instruction, self.env, self.context))
        return agent

    def read_json(self, name):
        return json.loads((self.logs_dir / name).read_text())

    def step_messages(self, instruction):
        """Returns the trajectory steps from the user step of `instruction` to the end."""
        steps = self.read_json("trajectory.json")["steps"]
        start = max(i for i, s in enumerate(steps) if s["source"] == "user" and s["message"] == instruction)
        return steps[start:]

    # Guards on the test data (equivalence classes of the first reply).

    def test_test_data_has_expected_json_classes(self):
        for name, text in NO_JSON_REPLIES.items():
            with self.subTest(name):
                self.assertIsNone(find_json(text.strip()))
        self.assertIsNotNone(find_json(VALID_JSON))
        self.assertIsNotNone(find_json(PROSE_FENCE))

    def test_json_followup_prompt_is_a_nonempty_string(self):  # FU-2
        self.assertIsInstance(JSON_FOLLOWUP, str)
        self.assertTrue(JSON_FOLLOWUP.strip())

    # FU-1: no trigger. Unchanged behavior: exactly 1 call.

    def test_makes_one_call_when_reply_is_json(self):  # FU-1
        self.run_step([reply(VALID_JSON)])
        self.assertEqual(len(self.llm.calls), 1)
        self.assertEqual(self.env.uploads[JSON_PATH], VALID_JSON + "\n")

    def test_makes_one_call_when_reply_is_prose_with_json_fence(self):  # FU-1
        self.run_step([reply(PROSE_FENCE)])
        self.assertEqual(len(self.llm.calls), 1)
        self.assertEqual(self.env.uploads[JSON_PATH], VALID_JSON + "\n")

    def test_makes_one_call_when_target_is_markdown(self):  # FU-1
        self.run_step([reply(LABEL)], instruction=STEP_1_MD)
        self.assertEqual(len(self.llm.calls), 1)
        self.assertEqual(self.env.uploads["/app/answers/1.md"], "A\n")

    def test_no_followup_files_when_reply_is_json(self):  # FU-7
        self.run_step([reply(VALID_JSON)])
        self.assertFalse((self.logs_dir / "followup_response.md").exists())
        self.assertFalse((self.logs_dir / "llm_call_followup.json").exists())

    # FU-1, FU-8: no trigger. New behavior.

    def test_makes_one_call_when_option_is_off(self):  # FU-1
        self.run_step([reply(LABEL)], max_json_followups=0)
        self.assertEqual(len(self.llm.calls), 1)
        self.assertEqual(self.env.uploads[JSON_PATH], "A\n")
        self.assertIs(self.context.metadata["json_followup"], False)

    def test_metadata_is_false_without_followup(self):  # FU-8
        for name, instruction, text in [("json", STEP_1, VALID_JSON), ("md", STEP_1_MD, LABEL)]:
            with self.subTest(name):
                self.context = SimpleNamespace()
                self.run_step([reply(text)], instruction=instruction)
                self.assertIs(self.context.metadata["json_followup"], False)

    # FU-1 .. FU-4: trigger.

    def test_followup_call_for_each_reply_without_json(self):  # FU-1, FU-2, FU-4
        for name, first in NO_JSON_REPLIES.items():
            with self.subTest(name):
                self.env.uploads.clear()
                self.context = SimpleNamespace()
                self.run_step([reply(first), reply(VALID_JSON)])
                self.assertEqual(len(self.llm.calls), 2)
                self.assertEqual(self.llm.calls[1].prompt, JSON_FOLLOWUP)
                self.assertEqual(self.env.uploads[JSON_PATH], VALID_JSON + "\n")
                self.assertIs(self.context.metadata["json_followup"], True)

    def test_followup_history_is_first_call_plus_first_reply(self):  # FU-2
        self.run_step([reply(LABEL), reply(VALID_JSON)])
        first, second = self.llm.calls
        expected = [
            *first.message_history,
            {"role": "user", "content": first.prompt},
            {"role": "assistant", "content": LABEL},
        ]
        self.assertEqual(second.message_history, expected)

    def test_followup_logs_to_its_own_file(self):  # FU-3
        self.run_step([reply(LABEL), reply(VALID_JSON)])
        first, second = self.llm.calls
        self.assertEqual(first.logging_path, self.logs_dir / "llm_call.json")
        self.assertEqual(second.logging_path, self.logs_dir / "llm_call_followup.json")

    def test_answer_is_extracted_from_prose_fence_in_second_reply(self):  # FU-4
        self.run_step([reply(LABEL), reply(PROSE_FENCE)])
        expected = clean_reply(PROSE_FENCE, PurePosixPath(JSON_PATH))
        self.assertEqual(self.env.uploads[JSON_PATH], expected)
        self.assertEqual(expected, VALID_JSON + "\n")

    def test_keeps_first_reply_and_stops_when_second_reply_has_no_json(self):  # FU-2, FU-4
        # Three replies are scripted: a third call would take "C".
        self.run_step([reply(LABEL), reply("B"), reply("C")], max_json_followups=1)
        self.assertEqual(len(self.llm.calls), 2)
        self.assertEqual(self.env.uploads[JSON_PATH], "A\n")
        self.assertIs(self.context.metadata["json_followup"], True)

    # FU-5: messages.json and later steps.

    def test_messages_json_excludes_followup(self):  # FU-5
        self.run_step([reply(LABEL), reply(VALID_JSON)])
        messages = self.read_json("messages.json")
        self.assertEqual(messages[-1], {"role": "assistant", "content": LABEL})
        self.assertEqual(messages[-2]["role"], "user")
        self.assertEqual(len(messages), 3)
        self.assertNotIn(JSON_FOLLOWUP, json.dumps(messages))
        self.assertNotIn("selected", json.dumps(messages))

    def test_later_step_prompt_excludes_followup(self):  # FU-5
        """The follow-up question and its reply never reach a later step.

        In single-turn mode the later step sends the system message and one
        user message, so the check is on that message, not on a history.
        """
        agent = self.run_step([reply(LABEL), reply(VALID_JSON), reply(VALID_JSON)])
        asyncio.run(agent.resume(STEP_2, self.env, self.context))
        self.assertEqual(len(self.llm.calls), 3)
        third = self.llm.calls[2]
        self.assertEqual([m["role"] for m in third.message_history], ["system"])
        sent = json.dumps([*third.message_history, {"role": "user", "content": third.prompt}])
        self.assertNotIn(JSON_FOLLOWUP, sent)
        self.assertNotIn("selected", sent)  # the model's own replies stay out
        self.assertIn("Which kernel is smooth?", sent)  # the earlier question is in

    # FU-6: trajectory.json.

    def test_trajectory_has_four_messages_in_order(self):  # FU-6
        self.run_step([reply(LABEL, usage(10, 2)), reply(VALID_JSON, usage(20, 5))])
        steps = self.step_messages(STEP_1)
        self.assertEqual(
            [(s["source"], s["message"]) for s in steps],
            [("user", STEP_1), ("agent", LABEL), ("user", JSON_FOLLOWUP), ("agent", VALID_JSON)],
        )
        agents = [s for s in steps if s["source"] == "agent"]
        self.assertEqual([s["llm_call_count"] for s in agents], [1, 1])
        self.assertEqual(
            [(s["metrics"]["prompt_tokens"], s["metrics"]["completion_tokens"]) for s in agents],
            [(10, 2), (20, 5)],
        )

    def test_trajectory_totals_sum_both_calls(self):  # FU-6
        self.run_step([reply(LABEL, usage(10, 2)), reply(VALID_JSON, usage(20, 5))])
        totals = self.read_json("trajectory.json")["final_metrics"]
        self.assertEqual(totals["total_prompt_tokens"], 30)
        self.assertEqual(totals["total_completion_tokens"], 7)

    def test_later_trajectory_copies_step_without_followup(self):  # FU-6
        agent = self.run_step([reply(LABEL), reply(VALID_JSON), reply(VALID_JSON)])
        asyncio.run(agent.resume(STEP_2, self.env, self.context))
        steps = self.read_json("trajectory.json")["steps"]
        copied = [(s["source"], s["message"]) for s in steps if s.get("is_copied_context")]
        self.assertEqual(copied[-2:], [("user", STEP_1), ("agent", LABEL)])
        self.assertNotIn(JSON_FOLLOWUP, [s["message"] for s in steps])
        self.assertEqual(
            [(s["source"], s["message"]) for s in self.step_messages(STEP_2)],
            [("user", STEP_2), ("agent", VALID_JSON)],
        )

    # FU-7: step files.

    def test_step_files_hold_both_replies(self):  # FU-7
        self.run_step([reply(LABEL), reply(VALID_JSON)])
        self.assertEqual((self.logs_dir / "response.md").read_text().strip(), LABEL)
        self.assertEqual((self.logs_dir / "followup_response.md").read_text().strip(), VALID_JSON)

    def test_next_step_deletes_followup_files(self):  # FU-7
        agent = self.run_step([reply(LABEL), reply(VALID_JSON), reply(VALID_JSON)])
        self.assertTrue((self.logs_dir / "followup_response.md").exists())
        asyncio.run(agent.resume(STEP_2, self.env, self.context))
        self.assertFalse((self.logs_dir / "followup_response.md").exists())
        self.assertFalse((self.logs_dir / "llm_call_followup.json").exists())

    # FU-8: token counts in the context.

    def test_context_sums_usage_of_both_calls(self):  # FU-8
        self.run_step([reply(LABEL, usage(10, 2, 1, 0.25)), reply(VALID_JSON, usage(20, 5, 3, 0.5))])
        self.assertEqual(
            (self.context.n_input_tokens, self.context.n_output_tokens, self.context.n_cache_tokens),
            (30, 7, 4),
        )
        self.assertAlmostEqual(self.context.cost_usd, 0.75)

    def test_context_uses_the_only_usage_when_other_is_none(self):  # FU-8
        cases = {
            "first None": (None, usage(20, 5, 3, 0.5)),
            "second None": (usage(20, 5, 3, 0.5), None),
        }
        for name, (first, second) in cases.items():
            with self.subTest(name):
                self.context = SimpleNamespace()
                self.run_step([reply(LABEL, first), reply(VALID_JSON, second)])
                self.assertEqual(len(self.llm.calls), 2)
                self.assertEqual(
                    (self.context.n_input_tokens, self.context.n_output_tokens, self.context.n_cache_tokens),
                    (20, 5, 3),
                )
                self.assertAlmostEqual(self.context.cost_usd, 0.5)

    def test_context_has_no_token_counts_when_both_usages_are_none(self):  # FU-8
        self.run_step([reply(LABEL), reply(VALID_JSON)])
        self.assertEqual(len(self.llm.calls), 2)
        for field in ("n_input_tokens", "n_output_tokens", "n_cache_tokens", "cost_usd"):
            self.assertIsNone(getattr(self.context, field, None), field)


    # SH-3: the follow-up quotes the shape of the instruction.

    def test_followup_prompt_quotes_shape_of_instruction(self):  # SH-3
        self.run_step([reply(LABEL), reply(VALID_JSON)], instruction=STEP_SHAPE)
        self.assertEqual(len(self.llm.calls), 2)
        prompt = self.llm.calls[1].prompt
        self.assertIn(f"```json\n{SHAPE}\n```", prompt)
        self.assertEqual(prompt, json_followup_prompt(SHAPE))
        steps = self.step_messages(STEP_SHAPE)
        self.assertEqual([s["source"] for s in steps], ["user", "agent", "user", "agent"])
        self.assertEqual(steps[2]["message"], prompt)
        self.assertNotIn(prompt, json.dumps(self.read_json("messages.json")))


    # KEY-3: a reply with JSON but without the keys of the shape triggers the follow-up.

    def test_followup_when_reply_json_lacks_shape_keys(self):  # KEY-3
        self.run_step([reply(WRONG_KEY_JSON), reply(VALID_JSON)], instruction=STEP_SHAPE)
        self.assertEqual(len(self.llm.calls), 2)
        self.assertEqual(self.env.uploads[JSON_PATH], VALID_JSON + "\n")
        self.assertIs(self.context.metadata["json_followup"], True)

    def test_one_call_when_reply_json_has_shape_keys(self):  # KEY-3
        self.run_step([reply(PROSE_FENCE)], instruction=STEP_SHAPE)
        self.assertEqual(len(self.llm.calls), 1)
        self.assertEqual(self.env.uploads[JSON_PATH], VALID_JSON + "\n")

    def test_keeps_first_reply_when_both_replies_lack_shape_keys(self):  # KEY-3
        self.run_step(
            [reply(WRONG_KEY_JSON), reply('{"answer": "C"}'), reply(VALID_JSON)],
            instruction=STEP_SHAPE,
            max_json_followups=1,
        )
        self.assertEqual(len(self.llm.calls), 2)
        self.assertEqual(self.env.uploads[JSON_PATH], WRONG_KEY_JSON + "\n")

    def test_any_json_object_passes_when_instruction_has_no_shape(self):  # KEY-3
        self.run_step([reply(WRONG_KEY_JSON)], instruction=STEP_1)
        self.assertEqual(len(self.llm.calls), 1)
        self.assertEqual(self.env.uploads[JSON_PATH], WRONG_KEY_JSON + "\n")


    # RT-1 .. RT-6: up to max_json_followups follow-ups (default 3).

    def test_stops_after_three_followups_without_json(self):  # RT-1
        # Five replies are scripted: a fifth call would take VALID_JSON.
        self.run_step([reply(LABEL), reply("B"), reply("C"), reply("D"), reply(VALID_JSON)])
        self.assertEqual(len(self.llm.calls), 4)
        self.assertEqual(self.env.uploads[JSON_PATH], "A\n")
        self.assertIs(self.context.metadata["json_followup"], True)
        self.assertEqual(self.context.metadata["n_json_followups"], 3)

    def test_stops_at_first_followup_with_json(self):  # RT-2
        self.run_step([reply(LABEL), reply("B"), reply(VALID_JSON), reply('{"selected": ["B"]}')])
        self.assertEqual(len(self.llm.calls), 3)
        self.assertEqual(self.env.uploads[JSON_PATH], VALID_JSON + "\n")
        self.assertEqual(self.context.metadata["n_json_followups"], 2)

    def test_retries_wrong_keys_until_shape_matches(self):  # RT-2
        replies = [reply(WRONG_KEY_JSON), reply('{"answer": "C"}'), reply("x"), reply(VALID_JSON)]
        self.run_step(replies, instruction=STEP_SHAPE)
        self.assertEqual(len(self.llm.calls), 4)
        self.assertEqual(self.env.uploads[JSON_PATH], VALID_JSON + "\n")

    def test_option_limits_number_of_followups(self):  # RT-1
        for limit in (0, 1, 2, 5):
            with self.subTest(limit):
                self.context = SimpleNamespace()
                replies = [reply(LABEL)] + [reply("B")] * limit + [reply(VALID_JSON)]
                self.run_step(replies, max_json_followups=limit)
                self.assertEqual(len(self.llm.calls), 1 + limit)
                self.assertEqual(self.context.metadata["n_json_followups"], limit)

    def test_negative_option_is_rejected(self):  # RT-1
        with self.assertRaises(ValueError):
            self.make_agent([], max_json_followups=-1)

    def test_each_followup_resends_first_reply_only(self):  # RT-3
        self.run_step([reply(LABEL), reply("B"), reply("C"), reply(VALID_JSON)])
        first, *followups = self.llm.calls
        expected = [
            *first.message_history,
            {"role": "user", "content": first.prompt},
            {"role": "assistant", "content": LABEL},
        ]
        for call in followups:
            self.assertEqual(call.message_history, expected)
            self.assertEqual(call.prompt, JSON_FOLLOWUP)

    def test_each_followup_logs_to_its_own_files(self):  # RT-4
        self.run_step([reply(LABEL), reply("B"), reply("C"), reply(VALID_JSON)])
        paths = [call.logging_path.name for call in self.llm.calls]
        self.assertEqual(
            paths,
            ["llm_call.json", "llm_call_followup.json", "llm_call_followup_2.json", "llm_call_followup_3.json"],
        )
        for name, text in [
            ("followup_response.md", "B"),
            ("followup_response_2.md", "C"),
            ("followup_response_3.md", VALID_JSON),
        ]:
            self.assertEqual((self.logs_dir / name).read_text().strip(), text)

    def test_next_step_deletes_all_followup_files(self):  # RT-4
        agent = self.run_step([reply(LABEL), reply("B"), reply("C"), reply(VALID_JSON), reply(VALID_JSON)])
        asyncio.run(agent.resume(STEP_2, self.env, self.context))
        left = sorted(p.name for p in self.logs_dir.iterdir() if "followup" in p.name)
        self.assertEqual(left, [])

    def test_trajectory_and_context_hold_all_calls(self):  # RT-5, RT-6
        uses = [usage(10, 1), usage(20, 2), usage(30, 3), usage(40, 4, 1, 0.5)]
        texts = [LABEL, "B", "C", VALID_JSON]
        self.run_step([reply(t, u) for t, u in zip(texts, uses)])
        steps = self.step_messages(STEP_1)
        self.assertEqual(
            [(s["source"], s["message"]) for s in steps],
            [("user", STEP_1), ("agent", LABEL)]
            + [m for t in texts[1:] for m in (("user", JSON_FOLLOWUP), ("agent", t))],
        )
        totals = self.read_json("trajectory.json")["final_metrics"]
        self.assertEqual((totals["total_prompt_tokens"], totals["total_completion_tokens"]), (100, 10))
        self.assertEqual((self.context.n_input_tokens, self.context.n_output_tokens), (100, 10))
        self.assertEqual(len(self.read_json("messages.json")), 3)


class ShapeKeysTest(unittest.TestCase):
    """Spec items KEY-1 (shape_keys) and KEY-2 (lacks_json with keys)."""

    def test_returns_top_level_keys_of_dataset_shapes(self):  # KEY-1
        cases = {
            '{"selected": ["<label>"]}': {"selected"},
            '{"selected": "<label>"}': {"selected"},
            '{"answers": {"<label>": "<choice>"}}': {"answers"},
            '{\n    "value": <number>,\n    "unit": "<unit>"\n  }': {"value", "unit"},
        }
        for shape, keys in cases.items():
            with self.subTest(shape):
                self.assertEqual(shape_keys(shape), frozenset(keys))

    def test_returns_no_keys_without_object_shape(self):  # KEY-1
        for shape in [None, "", "[\"<label>\"]", '"<label>"', "{}"]:
            with self.subTest(shape):
                self.assertEqual(shape_keys(shape), frozenset())

    def test_ignores_colon_inside_string_values(self):  # KEY-1
        self.assertEqual(shape_keys('{"note": "a \\"b\\": c", "x": 1}'), frozenset({"note", "x"}))

    def test_lacks_json_checks_keys_of_json_target(self):  # KEY-2
        keys = frozenset({"selected"})
        cases = {
            VALID_JSON: False,
            PROSE_FENCE: False,
            '{"selected": ["A"], "why": "smooth"}': False,
            WRONG_KEY_JSON: True,
            '["A"]': True,
            '"A"': True,
            LABEL: True,
            EMPTY: True,
        }
        for content, expected in cases.items():
            with self.subTest(content):
                self.assertIs(lacks_json(content, JSON_PATH, keys), expected)

    def test_lacks_json_without_keys_accepts_any_json(self):  # KEY-2
        self.assertIs(lacks_json(WRONG_KEY_JSON, JSON_PATH), False)
        self.assertIs(lacks_json('["A"]', JSON_PATH), False)
        self.assertIs(lacks_json(LABEL, JSON_PATH), True)

    def test_lacks_json_is_false_for_other_targets(self):  # KEY-2
        self.assertIs(lacks_json(LABEL, "/app/answers/1.md", frozenset({"selected"})), False)


class JsonShapeTest(unittest.TestCase):
    """Spec items SH-1 (find_json_shape) and SH-2 (json_followup_prompt)."""

    def test_returns_shape_of_real_instruction(self):  # SH-1
        self.assertEqual(find_json_shape(STEP_SHAPE), SHAPE)

    def test_returns_last_json_block_when_two_exist(self):  # SH-1
        text = '```json\n{"first": 1}\n```\ntext\n```json\n{"last": 2}\n```\n'
        self.assertEqual(find_json_shape(text), '{"last": 2}')

    def test_ignores_later_block_with_other_tag(self):  # SH-1
        text = f"```json\n{SHAPE}\n```\n```python\nprint(1)\n```\n```\nraw\n```\n"
        self.assertEqual(find_json_shape(text), SHAPE)

    def test_strips_multiline_shape(self):  # SH-1
        text = '```json\n\n  {\n    "value": <number>\n  }  \n\n```'
        self.assertEqual(find_json_shape(text), '{\n    "value": <number>\n  }')

    def test_returns_none_without_json_block(self):  # SH-1
        cases = {
            "python block": "Shape:\n```python\nx = 1\n```\n",
            "untagged block": f"Shape:\n```\n{SHAPE}\n```\n",
            "no fence": STEP_1,
            "empty": "",
        }
        for name, text in cases.items():
            with self.subTest(name):
                self.assertIsNone(find_json_shape(text))

    def test_prompt_is_followup_constant_when_shape_is_none(self):  # SH-2
        self.assertEqual(json_followup_prompt(None), JSON_FOLLOWUP)

    def test_prompt_quotes_shape_in_json_fence(self):  # SH-2
        prompt = json_followup_prompt(SHAPE)
        self.assertTrue(prompt.startswith(JSON_FOLLOWUP))
        self.assertIn(f"```json\n{SHAPE}\n```", prompt)


if __name__ == "__main__":
    unittest.main()
