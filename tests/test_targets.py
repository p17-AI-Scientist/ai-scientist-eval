"""Tests for the optimizer candidate targets. Run: uv run python -m unittest discover tests"""

import tempfile
import unittest
from pathlib import Path

from harbor.skills import resolve_skills

from optimization.gepa_search.prompt import PromptTarget
from optimization.gepa_search.skill import SkillTarget, check_skill

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "exam-answering"


class SkillTargetTest(unittest.TestCase):
    def setUp(self):
        self.out = Path(tempfile.mkdtemp())
        self.target = SkillTarget(SKILL, max_chars=8000)
        self.seed = (SKILL / "SKILL.md").read_text()

    def test_seed_is_valid(self):
        self.assertIsNone(self.target.check(self.seed, SKILL))

    def test_write_keeps_scripts_and_replaces_skill_md(self):
        path = self.target.write(self.out, "abc", self.seed + "\nNew line.\n")
        self.assertEqual(path.name, "exam-answering")  # Harbor uses the folder name
        self.assertTrue((path / "scripts" / "check_answer.py").is_file())
        self.assertTrue((path / "SKILL.md").read_text().endswith("New line.\n"))
        self.assertEqual((SKILL / "SKILL.md").read_text(), self.seed)  # the source stays the same

    def test_candidate_replaces_the_skill_of_the_same_name(self):
        path = self.target.write(self.out, "abc", self.seed)
        agent = {"skills": [str(ROOT / "skills" / "exam-answering"), str(ROOT / "skills" / "calculator")]}
        self.target.apply(agent, path)
        resolved = {s.name: Path(s.source) for s in resolve_skills(agent["skills"])}
        self.assertEqual(set(resolved), {"exam-answering", "calculator"})
        self.assertEqual(resolved["exam-answering"], path.resolve())

    def test_bad_candidates(self):
        body = "\n# Text\n"
        self.assertIn("front matter", check_skill("no front matter", "exam-answering", 8000))
        self.assertIn("name: exam-answering", check_skill("---\nname: other\ndescription: d\n---\n" + body, "exam-answering", 8000))
        self.assertIn("description", check_skill("---\nname: exam-answering\n---\n" + body, "exam-answering", 8000))
        self.assertIn("limit", check_skill(self.seed, "exam-answering", 100))


class PromptTargetTest(unittest.TestCase):
    def test_apply_keeps_other_kwargs(self):
        target = PromptTarget(max_chars=4000)
        path = target.write(Path(tempfile.mkdtemp()), "abc", "Be careful.\n\n{{ instruction }}\n")
        self.assertIsNone(target.check(path.read_text(), path))
        agent = {"kwargs": {"version": "2.4.5"}}
        target.apply(agent, path)
        self.assertEqual(agent["kwargs"], {"version": "2.4.5", "prompt_template_path": str(path.resolve())})


if __name__ == "__main__":
    unittest.main()
