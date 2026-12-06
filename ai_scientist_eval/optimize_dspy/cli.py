"""Command-line options, the wiring of the parts, and the output files.

Output goes to jobs/gepa-dspy/<run name>/, which git ignores:
settings.json, summary.json, best_prompt.md.j2, history.json, templates/,
gepa/ (the DSPy GEPA log) and jobs/ (the Harbor jobs).
"""

import argparse
import asyncio
import json
import logging
import os
from datetime import datetime
from pathlib import Path

from ai_scientist_eval.harbor_io.config import (
    agent_of,
    load_job_config,
    resolve_task_names,
    split_tasks,
)
from ai_scientist_eval.harbor_io.runner import HarborRunner, RunnerOptions
from ai_scientist_eval.harbor_io.templates import (
    candidate_id,
    check_template,
    split_preamble,
    wrap_preamble,
)
from ai_scientist_eval.optimize_dspy.program import ExamTaker
from ai_scientist_eval.optimize_dspy.reflection import disable_dspy_cache, reflection_lm
from ai_scientist_eval.optimize_dspy.search import SearchSettings, run_search

log = logging.getLogger("optimize_dspy")

DEFAULT_REFLECTION_MODEL = "RCP-AIaaS/Qwen/Qwen3.5-397B-A17B"


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    p = argparse.ArgumentParser(description="GEPA prompt search with dspy.GEPA (see the package docstring).")
    p.add_argument("-c", "--config", action="append", required=True, help="Harbor YAML config, as in `harbor run -c`, for example configs/setups/B_train.yaml.")
    p.add_argument("--model", default=None, help="A part of the model name. It selects 1 agent if the config has one agent for each model, for example Qwen3.6 or DeepSeek.")
    p.add_argument("--seed", type=Path, required=True, help="Start template. It must end with {{ instruction }}.")
    p.add_argument("--run-name", default=None, help="Output folder name under jobs/gepa-dspy/. Default: dspy-<time>.")
    p.add_argument("--val-tasks", default=None, help="Comma-separated validation tasks. Default: the last third of each subject.")
    p.add_argument("--max-evals", type=int, default=30, help="Budget in trials (default: %(default)s).")
    p.add_argument("--minibatch", type=int, default=3, help="Train tasks for each reflection step (default: %(default)s).")
    p.add_argument("--reflection-model", default=DEFAULT_REFLECTION_MODEL, help="Model ID on the agent's endpoint (default: %(default)s).")
    p.add_argument("--reflection-max-tokens", type=int, default=16000, help="Output limit of the reflection model (default: %(default)s).")
    p.add_argument("--feedback", choices=["trajectory", "scores"], default="trajectory", help="trajectory: scores and the agent's messages. scores: scores only.")
    p.add_argument("--feedback-chars", type=int, default=2000, help="Maximum characters of agent messages for each step (default: %(default)s).")
    p.add_argument("--max-prompt-chars", type=int, default=4000, help="Longer candidates get 0 (default: %(default)s).")
    p.add_argument("--dry-run", action="store_true", help="Show the split and the settings, then stop.")
    return p.parse_args(argv)


def main(argv: list[str] | None = None) -> None:
    args = parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)-7s %(message)s", datefmt="%H:%M:%S")

    base_config = load_job_config(args.config, model=args.model)
    agent = agent_of(base_config)
    seed_template = args.seed.read_text()
    if error := check_template(seed_template, args.seed, args.max_prompt_chars):
        raise SystemExit(f"Seed {args.seed}: {error}")
    try:
        seed = split_preamble(seed_template)
    except ValueError as exc:
        raise SystemExit(f"Seed {args.seed}: {exc}") from exc
    names = asyncio.run(resolve_task_names(base_config))
    train, val = split_tasks(names, args.val_tasks.split(",") if args.val_tasks else None)
    threads = int(base_config.get("n_concurrent_trials") or 1)
    run_name = args.run_name or f"dspy-{datetime.now():%Y-%m-%d__%H-%M-%S}"
    out_dir = Path("jobs") / "gepa-dspy" / run_name
    settings = {
        "optimizer": "dspy.GEPA",
        "configs": args.config,
        "seed": str(args.seed),
        "agent": agent.get("name") or agent.get("import_path"),
        "model": agent.get("model_name"),
        "reflection_model": args.reflection_model,
        "train": train,
        "val": val,
        "max_evals": args.max_evals,
        "minibatch": args.minibatch,
        "threads": threads,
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

    disable_dspy_cache()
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
    )
    result = run_search(
        ExamTaker(runner, seed),
        train,
        val,
        reflection_lm(args.reflection_model, agent["base_url"], api_key, args.reflection_max_tokens),
        SearchSettings(args.max_evals, args.minibatch, threads, out_dir / "gepa"),
    )

    if runner.infra_error is not None:
        # dspy.GEPA scored the failed trials as 0, so its result is not valid.
        raise SystemExit(f"Search stopped, no best template: {runner.infra_error}")
    best_template = wrap_preamble(result.best_instructions)
    summary = {
        "best": candidate_id(best_template),
        "candidates": [
            {"id": candidate_id(wrap_preamble(text)), "val_score": score} for text, score in result.candidates
        ],
    }
    (out_dir / "summary.json").write_text(json.dumps(summary, indent=1))
    (out_dir / "best_prompt.md.j2").write_text(best_template)
    log.info("Best validation score: %.3f", max(score for _, score in result.candidates))
    log.info("Best template: %s", out_dir / "best_prompt.md.j2")
