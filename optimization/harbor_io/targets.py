"""What a candidate text changes in the agent config: the prompt template or one skill.

The runner writes each candidate to a file, checks it, and puts the file into
the agent config of the job:

- PromptTarget: the candidate is a Harbor prompt template (Setup C).
  It goes to agents[0].kwargs.prompt_template_path.
- SkillTarget: the candidate is the SKILL.md text of one skill (Setup D).
  The runner copies the skill folder (scripts and other files stay the same),
  replaces SKILL.md, and appends the folder to agents[0].skills. Harbor keeps
  the last skill of each name, so the candidate replaces the skill of the same
  name in the config, and the other skills stay.
"""

import re
import shutil
from pathlib import Path
from typing import Any, Protocol

from optimization.harbor_io.templates import check_template

SKILL_FILE = "SKILL.md"
_FRONT_MATTER = re.compile(r"\A---\n(?P<body>.*?)\n---\n", re.S)

SKILL_RULES = (
    "- Keep the front matter (the lines between the two '---' lines) at the "
    "top. Do not change the 'name' line. The 'description' line tells the agent "
    "when to load the skill: keep it one line.\n"
    "- Give general methods only: procedures, checklists, and checks. Do not put "
    "facts about a subject, a question, or an answer into the skill. The skill "
    "must work on exams of other subjects.\n"
    "- The scripts in the scripts/ folder stay the same. Refer to them by the "
    "same commands.\n"
    "- Keep the skill short."
)


class Target(Protocol):
    kind: str  # "prompt" or "skill"

    def write(self, out_dir: Path, cid: str, text: str) -> Path:
        """Write the candidate under out_dir. Return the path to give to apply()."""
        ...

    def check(self, text: str, path: Path) -> str | None:
        """Return an error text if the candidate is not valid, else None."""
        ...

    def apply(self, agent: dict[str, Any], path: Path) -> None:
        """Change the agent config in place, so that the agent uses the candidate."""
        ...


class PromptTarget:
    kind = "prompt"

    def __init__(self, max_chars: int):
        self.max_chars = max_chars

    def write(self, out_dir: Path, cid: str, text: str) -> Path:
        path = out_dir / "templates" / f"{cid}.md.j2"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
        return path

    def check(self, text: str, path: Path) -> str | None:
        return check_template(text, path, self.max_chars)

    def apply(self, agent: dict[str, Any], path: Path) -> None:
        agent["kwargs"] = {**(agent.get("kwargs") or {}), "prompt_template_path": str(path.resolve())}


class SkillTarget:
    kind = "skill"

    def __init__(self, skill_dir: Path, max_chars: int):
        if not (skill_dir / SKILL_FILE).is_file():
            raise SystemExit(f"{skill_dir} has no {SKILL_FILE}.")
        self.skill_dir = skill_dir
        self.name = skill_dir.name
        self.max_chars = max_chars

    def write(self, out_dir: Path, cid: str, text: str) -> Path:
        """Return the skill folder: out_dir/skills/<cid>/<name>/. Harbor uses the folder name."""
        path = out_dir / "skills" / cid / self.name
        if path.exists():
            shutil.rmtree(path)
        shutil.copytree(self.skill_dir, path, ignore=shutil.ignore_patterns("__pycache__", ".*"))
        (path / SKILL_FILE).write_text(text)
        return path

    def check(self, text: str, path: Path) -> str | None:
        return check_skill(text, self.name, self.max_chars)

    def apply(self, agent: dict[str, Any], path: Path) -> None:
        agent["skills"] = [*(agent.get("skills") or []), str(path.resolve())]


def check_skill(text: str, name: str, max_chars: int) -> str | None:
    """Return an error text if the SKILL.md text is not a valid skill named `name`."""
    if len(text) > max_chars:
        return f"The skill has {len(text)} characters. The limit is {max_chars}."
    match = _FRONT_MATTER.match(text)
    if not match:
        return "The skill must start with front matter between two '---' lines."
    fields = dict(re.findall(r"^(\w+):\s*(.*)$", match.group("body"), re.M))
    if fields.get("name", "").strip() != name:
        return f"The front matter must keep 'name: {name}'."
    if not fields.get("description", "").strip():
        return "The front matter must have a one-line 'description'."
    if not text[match.end():].strip():
        return "The skill has no text after the front matter."
    return None
