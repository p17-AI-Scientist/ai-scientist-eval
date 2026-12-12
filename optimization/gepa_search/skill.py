"""GEPA search for the SKILL.md text of one Setup D skill.

Each candidate is the full text of SKILL.md. The runner copies the skill folder,
replaces SKILL.md, and appends the copy to agents[0].skills. Harbor keeps the
last skill of each name, so the copy replaces the skill of the same name, and
the other skills stay. The scripts of the skill, the other skills and the
frozen Setup C prompt stay the same.

    uv run --group optimize --env-file .env python -m optimization.gepa_search.skill \\
        -c optimization/configs/gepa_skill_qwen.yaml \\
        --skill skills/exam-answering --max-evals 30
"""

import re
import shutil
from pathlib import Path
from typing import Annotated, Any

import typer

from optimization.gepa_search.core.options import (
    DEFAULT_FEEDBACK_CHARS,
    DEFAULT_MAX_EVALS,
    DEFAULT_MAX_PROMPT_CHARS,
    DEFAULT_MINIBATCH,
    DEFAULT_REFLECTION_MODEL,
    ConfigOption,
    DryRunOption,
    Feedback,
    FeedbackCharsOption,
    FeedbackOption,
    MaxEvalsOption,
    MaxPromptCharsOption,
    MinibatchOption,
    ReflectionModelOption,
    ResumeOption,
    RunNameOption,
    ValTasksOption,
)
from optimization.gepa_search.core.search import TASK_CONTEXT, SearchOptions, SearchSpec, parse_val_tasks, run_search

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


class SkillTarget:
    """A runner.Target for the SKILL.md of skill_dir, at most max_chars (> 0) characters.

    The candidate goes to skills/<id>/<name>/ (a copy of skill_dir) and is appended to
    agents[0].skills. Raises SystemExit if skill_dir has no SKILL.md.
    """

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


OBJECTIVE = (
    "Improve the SKILL.md file of an agent skill for a coding agent that takes "
    "written university exams in computer science. The agent loads the skill "
    "when it needs it. Higher scores mean more exam points."
)

BACKGROUND = (
    f"{TASK_CONTEXT}\n\nThe agent also has a fixed prompt and other fixed skills. "
    "Only this SKILL.md changes.\n\nRules for the skill:\n"
    f"{SKILL_RULES}"
)

BEST_FILE = f"best_{SKILL_FILE}"


def build_spec(skill: Path, seed: Path | None, max_prompt_chars: int) -> SearchSpec:
    """The spec for a search on `skill`.

    The start candidate is `seed`, else gepa.seed of the config, else the skill's SKILL.md.

    Raises:
        SystemExit: `skill` has no SKILL.md.
    """
    return SearchSpec(
        target=SkillTarget(skill, max_prompt_chars),
        seed_path=seed,
        objective=OBJECTIVE,
        background=BACKGROUND,
        best_file=BEST_FILE,
        skill_dir=skill,
        default_seed=skill / SKILL_FILE,
    )


def main(
    config: ConfigOption,
    skill: Annotated[Path, typer.Option(help="The skill folder whose SKILL.md the search changes.")],
    seed: Annotated[
        Path | None, typer.Option(help="Start SKILL.md. Default: gepa.seed of the config, else the SKILL.md of --skill.")
    ] = None,
    run_name: RunNameOption = None,
    val_tasks: ValTasksOption = None,
    max_evals: MaxEvalsOption = DEFAULT_MAX_EVALS,
    minibatch: MinibatchOption = DEFAULT_MINIBATCH,
    reflection_model: ReflectionModelOption = DEFAULT_REFLECTION_MODEL,
    feedback: FeedbackOption = Feedback.TRAJECTORY,
    feedback_chars: FeedbackCharsOption = DEFAULT_FEEDBACK_CHARS,
    max_prompt_chars: MaxPromptCharsOption = DEFAULT_MAX_PROMPT_CHARS,
    dry_run: DryRunOption = False,
    resume: ResumeOption = False,
) -> None:
    """Search the SKILL.md of one Setup D skill with GEPA."""
    options = SearchOptions(
        configs=config,
        run_name=run_name,
        val_tasks=parse_val_tasks(val_tasks),
        max_evals=max_evals,
        minibatch=minibatch,
        reflection_model=reflection_model,
        feedback=feedback,
        feedback_chars=feedback_chars,
        dry_run=dry_run,
        resume=resume,
    )
    run_search(build_spec(skill, seed, max_prompt_chars), options)


if __name__ == "__main__":
    typer.run(main)
