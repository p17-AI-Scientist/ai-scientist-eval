"""Check that clean_reply turns a raw model reply into the answer file text.

Every test traces to a clause of the clean_reply specification:
MD = rule 1 (.md), JSON_A..JSON_D = rules 2a..2d (.json), OTHER = rule 3.

Run: .venv/bin/python -m unittest tests.test_clean_reply
"""

import unittest
from pathlib import PurePosixPath

from agents.multistep_llm.messages import clean_reply

MD = PurePosixPath("/app/answers/20.md")
JSON = PurePosixPath("/app/answers/20.json")
TXT = PurePosixPath("/app/answers/20.txt")
PY = PurePosixPath("/app/answers/20.py")

# Real replies that produced invalid answer files. The middle of the prose is
# trimmed; the LaTeX braces and the trailing fenced JSON are kept exactly.
REPLY_ML_STEP_20 = (
    "\n\nThe kernel function is given by $k(\\boldsymbol{x}_i, \\boldsymbol{x}_j)"
    " = \\frac{1}{100}(\\boldsymbol{x}_i^\\top \\boldsymbol{x}_j + 1)^2$.\n"
    "$$ d = \\binom{2+2}{2} = \\binom{4}{2} = \\frac{4 \\times 3}{2} = 6 $$\n\n"
    "Therefore, the dimension $d$ is 6.\n\n"
    '```json\n{"selected": ["E"]}\n```'
)
REPLY_ML_STEP_18 = (
    "\n\nWe evaluate this for the points in the batch"
    " $\\mathcal{B}_t = \\{A, B\\}$.\n"
    "$$L = \\frac{1}{2}\\|\\boldsymbol{w}\\|_2^2 + \\sum_{i \\in \\mathcal{D}}"
    " \\max \\left\\{0, 1 - y_i \\left(\\boldsymbol{w}^\\top \\boldsymbol{x}_i"
    " + b\\right)\\right\\}$$\n\n"
    "This corresponds to option B.\n\n"
    '```json\n{"selected": ["B"]}\n```'
)
REPLY_PAI_STEP_34 = (
    "To find the expected discounted return $V^{\\pi_0}(S)$, we set up the"
    " Bellman equations.\n"
    "The value function is $V^{\\pi}(s) = \\mathbb{E}[\\sum_{t=0}^{\\infty}"
    " \\gamma^t R_t \\mid S_0=s]$.\n\n"
    "This matches option A.\n\n"
    '```json\n{"selected": ["A"]}\n```\n'
)


class MarkdownTargetTest(unittest.TestCase):
    """Rule 1: a .md answer is the stripped reply, never unwrapped."""

    def test_returns_stripped_reply_with_one_newline(self):  # MD
        self.assertEqual(clean_reply("  \n# Title\n\nText.  \n\n", MD), "# Title\n\nText.\n")

    def test_keeps_single_fence_when_reply_is_only_a_fence(self):  # MD
        reply = '```json\n{"selected": ["A"]}\n```'
        self.assertEqual(clean_reply(reply, MD), reply + "\n")

    def test_keeps_prose_and_fence_unchanged(self):  # MD
        self.assertEqual(clean_reply(REPLY_ML_STEP_20, MD), REPLY_ML_STEP_20.strip() + "\n")

    def test_returns_newline_for_empty_reply(self):  # MD
        self.assertEqual(clean_reply("", MD), "\n")


class JsonTargetValidReplyTest(unittest.TestCase):
    """Rule 2a: a reply that already is JSON is kept unchanged."""

    def test_keeps_object_and_strips_surrounding_whitespace(self):  # JSON_A
        self.assertEqual(clean_reply('\n  {"selected": ["A"]}  \n', JSON), '{"selected": ["A"]}\n')

    def test_keeps_array(self):  # JSON_A
        self.assertEqual(clean_reply("[1, 2]", JSON), "[1, 2]\n")

    def test_keeps_multiline_object_formatting(self):  # JSON_A
        reply = '{\n  "selected": ["A", "C"]\n}'
        self.assertEqual(clean_reply(reply, JSON), reply + "\n")


class JsonTargetFenceTest(unittest.TestCase):
    """Rule 2b: the last fenced block that parses as JSON is the answer."""

    def test_unwraps_single_fence_with_language_tag(self):  # JSON_B
        self.assertEqual(clean_reply('```json\n{"selected": ["A"]}\n```', JSON), '{"selected": ["A"]}\n')

    def test_unwraps_single_fence_without_language_tag(self):  # JSON_B
        self.assertEqual(clean_reply('```\n{"selected": ["A"]}\n```', JSON), '{"selected": ["A"]}\n')

    def test_extracts_trailing_fence_after_latex_prose_step_20(self):  # JSON_B
        self.assertEqual(clean_reply(REPLY_ML_STEP_20, JSON), '{"selected": ["E"]}\n')

    def test_extracts_trailing_fence_after_latex_prose_step_18(self):  # JSON_B
        self.assertEqual(clean_reply(REPLY_ML_STEP_18, JSON), '{"selected": ["B"]}\n')

    def test_extracts_trailing_fence_after_latex_prose_step_34(self):  # JSON_B
        self.assertEqual(clean_reply(REPLY_PAI_STEP_34, JSON), '{"selected": ["A"]}\n')

    def test_returns_last_valid_fence_when_two_fences_parse(self):  # JSON_B
        reply = 'Draft:\n```json\n{"selected": ["A"]}\n```\nFinal:\n```json\n{"selected": ["C"]}\n```'
        self.assertEqual(clean_reply(reply, JSON), '{"selected": ["C"]}\n')

    def test_skips_later_fence_that_does_not_parse(self):  # JSON_B
        reply = 'Answer:\n```json\n{"selected": ["D"]}\n```\nCheck:\n```python\nprint(1)\n```'
        self.assertEqual(clean_reply(reply, JSON), '{"selected": ["D"]}\n')

    def test_prefers_fence_over_later_object_in_prose(self):  # JSON_B before JSON_C
        reply = 'Answer:\n```json\n{"selected": ["A"]}\n```\nNot {"selected": ["B"]}.'
        self.assertEqual(clean_reply(reply, JSON), '{"selected": ["A"]}\n')

    def test_keeps_formatting_of_fence_content(self):  # JSON_B
        reply = 'Answer:\n```json\n{\n  "selected": ["A"]\n}\n```'
        self.assertEqual(clean_reply(reply, JSON), '{\n  "selected": ["A"]\n}\n')

    def test_extracts_fence_from_reply_with_windows_line_endings(self):  # JSON_B
        reply = 'Answer:\r\n```json\r\n{"selected": ["D"]}\r\n```\r\n'
        self.assertEqual(clean_reply(reply, JSON), '{"selected": ["D"]}\n')


class JsonTargetProseObjectTest(unittest.TestCase):
    """Rule 2c: the last JSON object embedded in prose is the answer."""

    def test_extracts_object_at_end_of_sentence(self):  # JSON_C
        reply = 'Thus, so the answer is {"selected": ["B"]}.'
        self.assertEqual(clean_reply(reply, JSON), '{"selected": ["B"]}\n')

    def test_returns_outermost_object_when_nested(self):  # JSON_C
        reply = 'Result: {"answer": {"selected": ["B"]}} done.'
        self.assertEqual(clean_reply(reply, JSON), '{"answer": {"selected": ["B"]}}\n')

    def test_returns_last_of_two_objects(self):  # JSON_C
        reply = 'First {"selected": ["A"]}, then {"selected": ["C"]}.'
        self.assertEqual(clean_reply(reply, JSON), '{"selected": ["C"]}\n')

    def test_ignores_latex_braces_before_object(self):  # JSON_C
        reply = 'Since $\\boldsymbol{x} \\in \\{0, 1\\}$, the answer is {"selected": ["C"]}'
        self.assertEqual(clean_reply(reply, JSON), '{"selected": ["C"]}\n')

    def test_ignores_latex_braces_after_object(self):  # JSON_C
        reply = 'The answer is {"selected": ["C"]} because $\\frac{1}{2} < 1$.'
        self.assertEqual(clean_reply(reply, JSON), '{"selected": ["C"]}\n')

    def test_extracts_object_when_only_fence_is_invalid(self):  # JSON_B skip -> JSON_C
        reply = 'Answer {"selected": ["E"]}\n```\nnot json\n```'
        self.assertEqual(clean_reply(reply, JSON), '{"selected": ["E"]}\n')


class JsonTargetFallbackTest(unittest.TestCase):
    """Rule 2d: when nothing parses, the old behavior applies."""

    def test_returns_label_only_reply(self):  # JSON_D
        self.assertEqual(clean_reply("A", JSON), "A\n")

    def test_returns_newline_for_empty_reply(self):  # JSON_D
        self.assertEqual(clean_reply("", JSON), "\n")

    def test_returns_newline_for_whitespace_only_reply(self):  # JSON_D
        self.assertEqual(clean_reply(" \n\t ", JSON), "\n")

    def test_unwraps_single_fence_with_invalid_json(self):  # JSON_D
        self.assertEqual(clean_reply("```json\n{selected: B}\n```", JSON), "{selected: B}\n")

    def test_keeps_latex_prose_without_json(self):  # JSON_D
        reply = "  Since $\\frac{1}{2}$ and $\\boldsymbol{x}$, choose B.  "
        self.assertEqual(clean_reply(reply, JSON), reply.strip() + "\n")

    def test_keeps_prose_and_invalid_fence_unchanged(self):  # JSON_D
        reply = "Answer:\n```json\n{selected: B}\n```"
        self.assertEqual(clean_reply(reply, JSON), reply + "\n")


class OtherTargetTest(unittest.TestCase):
    """Rule 3: other suffixes only unwrap a reply that is exactly one fence."""

    def test_unwraps_single_fence_for_txt(self):  # OTHER
        self.assertEqual(clean_reply("```\n42\n```", TXT), "42\n")

    def test_unwraps_single_fence_with_tag_for_py(self):  # OTHER
        self.assertEqual(clean_reply("\n```python\nprint(1)\n```\n", PY), "print(1)\n")

    def test_keeps_prose_and_fence_unchanged_for_txt(self):  # OTHER
        self.assertEqual(clean_reply(REPLY_ML_STEP_20, TXT), REPLY_ML_STEP_20.strip() + "\n")

    def test_keeps_object_in_prose_unchanged_for_txt(self):  # OTHER
        reply = 'The answer is {"selected": ["B"]}.'
        self.assertEqual(clean_reply(reply, TXT), reply + "\n")

    def test_returns_newline_for_empty_reply(self):  # OTHER
        self.assertEqual(clean_reply("", PY), "\n")


if __name__ == "__main__":
    unittest.main()
