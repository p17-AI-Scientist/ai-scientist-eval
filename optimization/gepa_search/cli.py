"""GEPA search for a Setup C prompt template or a Setup D skill, with gepa.optimize_anything.

Adapted from harbor-cookbook/harbor_cookbook/gepa (GEPA on MedAgentBench).

Setup C, search the prompt template (each candidate replaces the prompt of
the Setup C config):

    uv run --group optimize python -m optimization.gepa_search \\
        -c configs/C_train.yaml --model Qwen3.6 \\
        --seed configs/prompts/exam_v0.md.j2 --max-evals 30

Setup D, search the SKILL.md text of one skill (start from Setup D, with the
frozen Setup C prompt; the other skills and the scripts stay the same):

    uv run --group optimize python -m optimization.gepa_search \\
        -c configs/D_train.yaml --model Qwen3.6 \\
        --skill skills/exam-answering --max-evals 30

The C and D configs have one agent for each model. --model selects one of
them. The B configs have three harnesses: do not search on them.

For a prompt search, the candidate is the full text of a Harbor prompt
template. The template must hold `{{ instruction }}`, and Harbor applies it to
each step of a task. For a skill search, the candidate is the full text of
SKILL.md (see optimization.harbor_io.targets). To evaluate candidates, the
script runs one Harbor job for each candidate, with the same YAML configs as
`harbor run` (see optimization.harbor_io). Thus the agent, the judge, the
timeouts and the concurrency are the same as in a usual run. One evaluation is one trial: one task with all its steps. The score
is the exam points of the trial divided by the maximum points of the task.

Changes from the cookbook recipe:
- Tasks with more than one step: the script reads the results of each step.
- The agent and the judge come from our YAML configs, with resume_trajectory.
- The reflection model uses the endpoint and the key of the agent.

Data protection (BLUE_DOC section 8): the reflection model gets the step
scores, the step errors and the agent's own messages. It never gets the
verifier output, because the judge text can quote the reference solution.
The reflection model uses the agent's endpoint, so the exam content goes to
no other service. All output goes to jobs/gepa/<run name>/, which git ignores.
"""

import argparse
import asyncio
import json
import logging
import os
from collections import defaultdict
from datetime import datetime
from pathlib import Path

from optimization.harbor_io.config import (
    agent_of,
    load_job_config,
    resolve_task_names,
    split_tasks,
)
from optimization.harbor_io.results import Outcome
from optimization.harbor_io.runner import HarborRunner, RunnerOptions
from optimization.harbor_io.targets import (
    SKILL_FILE,
    SKILL_RULES,
    PromptTarget,
    SkillTarget,
)
from optimization.harbor_io.templates import (
    INSTRUCTION_VAR,
    PROMPT_RULES,
    TASK_CONTEXT,
    candidate_id,
)

log = logging.getLogger("gepa_search")

# Model ID on the agent's OpenAI-compatible endpoint.
DEFAULT_REFLECTION_MODEL = "RCP-AIaaS/Qwen/Qwen3.5-397B-A17B"

OBJECTIVE = (
    "Improve a prompt template for a coding agent that takes written university "
    "exams in computer science. The template wraps the instruction of each exam "
    "question part. Higher scores mean more exam points."
)

BACKGROUND = (
    f"{TASK_CONTEXT}\n\nRules for the template:\n"
    f"- Keep the line {INSTRUCTION_VAR} exactly once. Harbor puts the instruction of the part there.\n"
    f"{PROMPT_RULES}"
)

OBJECTIVE_SKILL = (
    "Improve the SKILL.md file of an agent skill for a coding agent that takes "
    "written university exams in computer science. The agent loads the skill "
    "when it needs it. Higher scores mean more exam points."
)

BACKGROUND_SKILL = (
    f"{TASK_CONTEXT}\n\nThe agent also has a fixed prompt and other fixed skills. "
    "Only this SKILL.md changes.\n\nRules for the skill:\n"
    f"{SKILL_RULES}"
)


class HarborEvaluator:
    """GEPA batch evaluator: one Harbor job for each candidate in the batch."""

    def __init__(self, runner: HarborRunner):
        self.runner = runner

    def __call__(self, pairs: list[tuple[str, str]]) -> list[Outcome]:
        by_candidate: dict[str, list[str]] = defaultdict(list)
        for template, task in pairs:
            by_candidate[template].append(task)
        results: dict[tuple[str, str], Outcome] = {}
        for template, tasks in by_candidate.items():
            for task, outcome in self.runner.run(template, tasks).items():
                results[(template, task)] = outcome
        return [results[pair] for pair in pairs]


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("-c", "--config", action="append", required=True, help="Harbor YAML config, as in `harbor run -c`, for example configs/C_train.yaml.")
    p.add_argument("--model", default=None, help="A part of the model name. It selects 1 agent if the config has one agent for each model, for example Qwen3.6 or DeepSeek.")
    p.add_argument("--seed", type=Path, default=None, help="Start template (it must hold {{ instruction }}), or with --skill a start SKILL.md (default: the skill's SKILL.md).")
    p.add_argument("--skill", type=Path, default=None, help="Search the SKILL.md of this skill folder instead of the prompt template. The prompt of the config stays the same.")
    p.add_argument("--run-name", default=None, help="Output folder name under jobs/gepa/. Default: gepa-<time>.")
    p.add_argument("--val-tasks", default=None, help="Comma-separated validation tasks. Default: the last third of each subject.")
    p.add_argument("--max-evals", type=int, default=30, help="Budget in trials (default: %(default)s).")
    p.add_argument("--minibatch", type=int, default=3, help="Train tasks for each reflection step (default: %(default)s).")
    p.add_argument("--reflection-model", default=DEFAULT_REFLECTION_MODEL, help="Model ID on the agent's endpoint (default: %(default)s).")
    p.add_argument("--feedback", choices=["trajectory", "scores"], default="trajectory", help="trajectory: scores and the agent's messages. scores: scores only.")
    p.add_argument("--feedback-chars", type=int, default=2000, help="Maximum characters of agent messages for each step (default: %(default)s).")
    p.add_argument("--max-prompt-chars", type=int, default=4000, help="Longer candidates get 0 (default: %(default)s).")
    p.add_argument("--dry-run", action="store_true", help="Show the split and the settings, then stop.")
    return p.parse_args(argv)


def main(argv: list[str] | None = None) -> None:
    args = parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)-7s %(message)s", datefmt="%H:%M:%S")

    if args.skill:
        target = SkillTarget(args.skill, args.max_prompt_chars)
        seed_path = args.seed or args.skill / SKILL_FILE
        base_config = load_job_config(args.config, model=args.model)
        objective, background, best_file = OBJECTIVE_SKILL, BACKGROUND_SKILL, f"best_{SKILL_FILE}"
    else:
        if args.seed is None:
            raise SystemExit("Give --seed (a prompt template), or --skill for a skill search.")
        target = PromptTarget(args.max_prompt_chars)
        seed_path = args.seed
        base_config = load_job_config(args.config, model=args.model)
        objective, background, best_file = OBJECTIVE, BACKGROUND, "best_prompt.md.j2"
    agent = agent_of(base_config)
    seed = seed_path.read_text()
    if error := target.check(seed, seed_path):
        raise SystemExit(f"Seed {seed_path}: {error}")
    names = asyncio.run(resolve_task_names(base_config))
    val_names = args.val_tasks.split(",") if args.val_tasks else None
    train, val = split_tasks(names, val_names)
    run_name = args.run_name or f"gepa-{datetime.now():%Y-%m-%d__%H-%M-%S}"
    out_dir = Path("jobs") / "gepa" / run_name
    settings = {
        "optimizer": "gepa.optimize_anything",
        "configs": args.config,
        "target": target.kind,
        "skill": str(args.skill) if args.skill else None,
        "skills": agent.get("skills") or [],
        "prompt_template": (agent.get("kwargs") or {}).get("prompt_template_path"),
        "seed": str(seed_path),
        "agent": agent.get("name") or agent.get("import_path"),
        "model": agent.get("model_name"),
        "reflection_model": args.reflection_model,
        "train": train,
        "val": val,
        "max_evals": args.max_evals,
        "minibatch": args.minibatch,
        "feedback": args.feedback,
    }
    print(json.dumps(settings, indent=1))
    if args.dry_run:
        return
    if not train or not val:
        raise SystemExit("Train and validation must each have at least 1 task.")
    api_key = os.environ.get(agent["model_api_key_name"])
    if not api_key:
        raise SystemExit(f"Set {agent['model_api_key_name']} in the environment.")

    # gepa is in the optional `optimize` dependency group.
    from gepa.optimize_anything import (
        EngineConfig,
        GEPAConfig,
        ReflectionConfig,
        optimize_anything,
    )

    out_dir.mkdir(parents=True, exist_ok=False)
    (out_dir / "settings.json").write_text(json.dumps(settings, indent=1))
    runner = HarborRunner(
        base_config,
        out_dir,
        RunnerOptions(
            with_messages=args.feedback == "trajectory",
            message_chars=args.feedback_chars,
            max_prompt_chars=args.max_prompt_chars,
        ),
        target,
    )
    result = optimize_anything(
        seed_candidate=seed,
        batch_evaluator=HarborEvaluator(runner),
        dataset=train,
        valset=val,
        objective=objective,
        background=background,
        config=GEPAConfig(
            engine=EngineConfig(
                run_dir=str(out_dir / "gepa"),
                max_metric_calls=args.max_evals,
                parallel=False,  # Harbor limits the concurrency inside each job.
                raise_on_exception=True,  # stop on InfraError instead of scoring 0
            ),
            reflection=ReflectionConfig(
                reflection_lm=f"openai/{args.reflection_model}",
                reflection_lm_kwargs={"api_base": agent["base_url"], "api_key": api_key},
                reflection_minibatch_size=args.minibatch,
            ),
        ),
    )

    candidates = [next(iter(c.values())) for c in result.candidates]
    summary = {
        "best": candidate_id(result.best_candidate),
        "candidates": [
            {"id": candidate_id(t), "val_score": s} for t, s in zip(candidates, result.val_aggregate_scores)
        ],
    }
    (out_dir / "summary.json").write_text(json.dumps(summary, indent=1))
    (out_dir / best_file).write_text(result.best_candidate)
    log.info("Best validation score: %.3f", result.val_aggregate_scores[result.best_idx])
    log.info("Best candidate: %s", out_dir / best_file)


if __name__ == "__main__":
    main()
