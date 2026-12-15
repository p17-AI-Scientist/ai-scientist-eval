"""The search flow that the prompt search and the skill search share.

A SearchSpec says what the search changes (prompt.py or skill.py builds it).
SearchOptions holds the command-line options. run_search() does the search:

1. Load the Harbor config and split the tasks into train and validation.
2. Run gepa.optimize_anything. Each candidate runs as one Harbor job with the
   same YAML configs as `harbor run` (see optimization.harbor_io), so the agent,
   the judge, the timeouts and the concurrency are the same as in a usual run.
   One evaluation is one trial: one task with all its steps. The score is the
   exam points of the trial divided by the maximum points of the task.
   Each time the validation score of a candidate is the best so far, the log
   shows its score and full text, and <best file> holds it (BestCandidateLog).
3. Write the outputs to jobs/gepa/<run name>/, which git ignores.

A stopped run (InfraError, Ctrl-C) continues with --resume --run-name <name>:
GEPA loads its state from <run>/gepa/, Harbor resumes a job folder of the same
name, and evaluated (candidate, task) pairs come from the GEPA cache.

Data protection (BLUE_DOC section 8): the reflection model gets the step
scores, the step errors and the agent's own messages. It never gets the
verifier output, because the judge text can quote the reference solution. The
reflection model uses the agent's endpoint, so the exam content goes to no
other service.

Adapted from harbor-cookbook/harbor_cookbook/gepa (GEPA on MedAgentBench).
"""

import asyncio
import json
import logging
import os
from collections.abc import Mapping
from dataclasses import dataclass, replace
from datetime import datetime
from pathlib import Path
from typing import TYPE_CHECKING, Any

from optimization.gepa_search.core.evaluator import HarborEvaluator
from optimization.gepa_search.core.options import DEFAULT_REFLECTION_MODEL, Feedback
from optimization.harbor_io.config import agent_of, load_job_config, pop_search_section, resolve_task_names, split_tasks
from optimization.harbor_io.runner import HarborRunner, RunnerOptions, Target, candidate_id

if TYPE_CHECKING:
    # gepa is in the optional `optimize` dependency group.
    from gepa.optimize_anything import GEPAConfig

log = logging.getLogger("gepa_search")

OUTPUT_ROOT = Path("jobs") / "gepa"

# Version of the score in history.json and the GEPA state. Version 1 (before
# 2026-12-10) multiplied the score by the number of steps of the task. A run
# resumes only with the same version, so that one state never mixes versions.
SCORE_VERSION = 2

# How GEPA names the tasks: see TaskLoader. Runs before 2026-12-14 used list
# positions ("position"), whose train and validation IDs share cache keys. The
# value is in settings.json, so --resume refuses such a run.
DATA_IDS = "task_name"

# The exam setting, for the reflection model. prompt.py and skill.py put it
# first in SearchSpec.background, before the rules of their candidate kind.
TASK_CONTEXT = (
    "The agent works in a Linux sandbox with python3 (standard library only) and "
    "a shell. Each task is one exam problem with 1 to 10 parts. Each part is one "
    "step: the agent gets the instruction of that part only, keeps its session "
    "from the earlier parts, and writes its answer to the file that the "
    "instruction names, as JSON or Markdown. An LLM judge grades open-ended "
    "parts; code checks grade multiple-choice parts."
)

# The eval configs of `harbor run`. The search uses optimization/configs/
# instead, so that an edit of an eval config cannot change a search.
EVAL_CONFIG_DIR = Path(__file__).resolve().parents[3] / "configs"


@dataclass(frozen=True)
class SearchSpec:
    """What the search changes, and how the reflection model sees it.

    Attributes:
        target: Where a candidate goes in the agent config.
        seed_path: The file with the start candidate from the command line
            (--seed). None: not given.
        objective: The goal of the search, for the reflection model.
        background: The task context and the rules for a candidate, for the
            reflection model.
        best_file: The file name of the best candidate in the output folder.
        skill_dir: The skill folder of a skill search. None for a prompt search.
        default_seed: The start candidate when neither --seed nor gepa.seed of
            the config gives one. None: no default.
    """

    target: Target
    seed_path: Path | None
    objective: str
    background: str
    best_file: str
    skill_dir: Path | None = None
    default_seed: Path | None = None


@dataclass(frozen=True)
class SearchOptions:
    """The command-line options that both searches share. See options.py.

    --max-prompt-chars is not a field: prompt.py and skill.py give it to their
    Target (PromptTarget, SkillTarget), whose check() rejects a longer
    candidate. The search flow itself does not use the limit.

    reflection_model None: run_search uses gepa.reflection_model of the
    config, else DEFAULT_REFLECTION_MODEL. After run_search resolves it, the
    value is never None.
    """

    configs: list[str]
    run_name: str | None
    val_tasks: list[str] | None
    max_evals: int
    minibatch: int
    reflection_model: str | None
    feedback: Feedback
    feedback_chars: int
    dry_run: bool
    resume: bool = False


def run_search(spec: SearchSpec, options: SearchOptions) -> None:
    """Run the search, or with options.dry_run only print the settings.

    Prints the settings as JSON. Without dry_run, writes settings.json,
    history.json, summary.json, spec.best_file, the Harbor jobs and the GEPA
    state to jobs/gepa/<run name>/.

    Raises:
        SystemExit: A config is in EVAL_CONFIG_DIR, or the config, the seed, the task split, the budget or the
            API key is not valid, or the output folder exists without --resume, or --resume does not match it.
        InfraError: Trials failed for infrastructure reasons after all retries.
    """
    logging.basicConfig(
        level=logging.INFO, format="%(asctime)s %(levelname)-7s %(message)s", datefmt="%H:%M:%S"
    )
    reject_eval_configs(options.configs, EVAL_CONFIG_DIR)
    base_config = load_job_config(options.configs)
    # A command-line option overrides the same value in the config's gepa section.
    section = pop_search_section(base_config)
    seed_path = spec.seed_path or section.seed or spec.default_seed
    if seed_path is None:
        raise SystemExit("Give the start candidate with --seed or with gepa.seed in the config.")
    spec = replace(spec, seed_path=seed_path)
    options = replace(
        options,
        run_name=options.run_name or section.run_name,
        val_tasks=options.val_tasks or section.val_tasks,
        reflection_model=options.reflection_model or section.reflection_model or DEFAULT_REFLECTION_MODEL,
    )
    agent = agent_of(base_config)
    seed = read_seed(spec.target, spec.seed_path)
    names = asyncio.run(resolve_task_names(base_config))
    train, val = split_tasks(names, options.val_tasks, section.exclude_tasks)
    settings = build_settings(spec, options, agent, train, val, section.exclude_tasks or [])
    print(json.dumps(settings, indent=1))
    if options.dry_run:
        return
    if not train or not val:
        raise SystemExit(
            "Train and validation must each have at least 1 task. Give tasks of at least 3 exams, "
            "gepa.val_tasks in the config, or --val-tasks."
        )
    if settings["proposals"][1] < 1:
        raise SystemExit(f"--max-evals {options.max_evals} leaves no trials for a proposal. See settings 'proposals'.")
    api_key = require_api_key(agent, os.environ)

    out_dir = prepare_out_dir(options, settings, datetime.now())
    runner = HarborRunner(base_config, out_dir, _runner_options(options), spec.target)

    from gepa.optimize_anything import optimize_anything

    result = optimize_anything(
        seed_candidate=seed,
        batch_evaluator=HarborEvaluator(runner),
        dataset=TaskLoader(train),
        valset=TaskLoader(val),
        objective=spec.objective,
        background=spec.background,
        config=make_gepa_config(options, agent, api_key, out_dir, [BestCandidateLog(out_dir / spec.best_file)]),
    )
    best_path = write_outputs(out_dir, result, spec.best_file)
    log.info("Best validation score: %.3f", result.val_aggregate_scores[result.best_idx])
    log.info("Best candidate: %s", best_path)


class TaskLoader:
    """A GEPA DataLoader whose data IDs are the task names; each item is its task name.

    GEPA caches each result under (candidate, data ID). A plain list gets the
    IDs 0, 1, ... in both the train set and the validation set, so the score of
    a candidate on train task i was also taken as its score on validation task
    i, and that validation task never ran (gepa 0.1.4). Task names are unique
    across both sets, so one key belongs to one task.

    The loader does not change after construction.
    """

    def __init__(self, tasks: list[str]):
        """Raises ValueError if a task occurs more than once (the message names it)."""
        duplicates = sorted({t for t in tasks if tasks.count(t) > 1})
        if duplicates:
            raise ValueError(f"Tasks occur more than once: {duplicates}")
        self._tasks = list(tasks)
        self._known = set(tasks)

    def all_ids(self) -> list[str]:
        """The task names, in construction order. A fresh list."""
        return list(self._tasks)

    def fetch(self, ids: list[str]) -> list[str]:
        """The items of `ids`, in the order of `ids` (repeats kept).

        Raises KeyError if an ID is not a task of the loader.
        """
        unknown = [i for i in ids if i not in self._known]
        if unknown:
            raise KeyError(f"Not tasks of this loader: {unknown}")
        return list(ids)

    def __len__(self) -> int:
        return len(self._tasks)


def reject_eval_configs(paths: list[str], eval_dir: Path) -> None:
    """Stop if a config path is in eval_dir or in a folder below it.

    Raises:
        SystemExit: The message names the first such path.
    """
    eval_dir = eval_dir.resolve()
    for path in paths:
        if Path(path).resolve().is_relative_to(eval_dir):
            raise SystemExit(
                f"{path} is an eval config of `harbor run`. "
                "Give a search config from optimization/configs/."
            )


def read_seed(target: Target, path: Path) -> str:
    """Return the text of the start candidate.

    Raises:
        SystemExit: The text fails target.check. The message names the path.
    """
    text = path.read_text()
    if error := target.check(text, path):
        raise SystemExit(f"Seed {path}: {error}")
    return text


def parse_val_tasks(value: str | None) -> list[str] | None:
    """Task names from a comma-separated list. None or no names gives None."""
    if not value:
        return None
    names = [name.strip() for name in value.split(",") if name.strip()]
    return names or None


def prepare_out_dir(options: SearchOptions, settings: dict[str, Any], now: datetime) -> Path:
    """The output folder. A new run creates it and writes settings.json.

    With options.resume, the folder jobs/gepa/<options.run_name> must exist and
    its settings.json must equal `settings`; nothing is written.

    Raises:
        SystemExit: A new run's folder exists; or for --resume: no --run-name,
            no settings.json, or settings that differ (the message names the keys).
    """
    if not options.resume:
        out_dir = OUTPUT_ROOT / (options.run_name or default_run_name(now))
        if out_dir.exists():
            raise SystemExit(f"{out_dir} exists. Give another --run-name, or add --resume to continue it.")
        out_dir.mkdir(parents=True)
        (out_dir / "settings.json").write_text(json.dumps(settings, indent=1))
        return out_dir
    if not options.run_name:
        raise SystemExit("--resume needs --run-name.")
    out_dir = OUTPUT_ROOT / options.run_name
    settings_path = out_dir / "settings.json"
    if not settings_path.is_file():
        raise SystemExit(f"{settings_path} does not exist. Nothing to resume.")
    old = json.loads(settings_path.read_text())
    changed = sorted(k for k in old.keys() | settings.keys() if old.get(k) != settings.get(k))
    if changed:
        raise SystemExit(f"Cannot resume {out_dir}: settings {changed} differ from its settings.json.")
    return out_dir


def proposal_range(max_evals: int, minibatch: int, n_val: int) -> tuple[int, int]:
    """(fewest, most) candidate proposals that max_evals trials pay for.

    The seed costs n_val trials. Each proposal costs 2 x minibatch trials, and
    n_val more if the child is better than its parent (fewest: every child is
    better; most: none is). Cached (candidate, task) pairs can give more.
    """
    left = max_evals - n_val
    if left <= 0:
        return 0, 0
    return left // (2 * minibatch + n_val), left // (2 * minibatch)


def default_run_name(now: datetime) -> str:
    return f"gepa-{now:%Y-%m-%d__%H-%M-%S}"


def require_api_key(agent: dict[str, Any], environ: Mapping[str, str]) -> str:
    """The value of the environment variable that agent["model_api_key_name"] names.

    Raises:
        SystemExit: The variable is not set or is empty.
    """
    name = agent["model_api_key_name"]
    if not environ.get(name):
        raise SystemExit(f"Set {name} in the environment.")
    return environ[name]


def build_settings(
    spec: SearchSpec,
    options: SearchOptions,
    agent: dict[str, Any],
    train: list[str],
    val: list[str],
    excluded: list[str] | None = None,
) -> dict[str, Any]:
    """The run settings for settings.json. The result is JSON-serializable.

    excluded: the tasks in neither set (None: no task).
    """
    return {
        "optimizer": "gepa.optimize_anything",
        "configs": options.configs,
        "target": spec.target.kind,
        "skill": str(spec.skill_dir) if spec.skill_dir else None,
        "skills": agent.get("skills") or [],
        "prompt_template": (agent.get("kwargs") or {}).get("prompt_template_path"),
        "seed": str(spec.seed_path),
        "agent": agent.get("name") or agent.get("import_path"),
        "model": agent.get("model_name"),
        "reflection_model": options.reflection_model,
        "train": train,
        "val": val,
        "max_evals": options.max_evals,
        "minibatch": options.minibatch,
        "proposals": list(proposal_range(options.max_evals, options.minibatch, len(val))),
        "feedback": options.feedback.value,
        "score_version": SCORE_VERSION,
        "excluded": list(excluded or []),
        "data_ids": DATA_IDS,
    }


def make_gepa_config(
    options: SearchOptions,
    agent: dict[str, Any],
    api_key: str,
    out_dir: Path,
    callbacks: list[Any] | None = None,
) -> "GEPAConfig":
    """The GEPA settings. The reflection model uses the agent's endpoint and key.

    callbacks: gepa GEPACallback objects (None: no callbacks).
    """
    from gepa.optimize_anything import EngineConfig, GEPAConfig, ReflectionConfig

    return GEPAConfig(
        callbacks=callbacks,
        engine=EngineConfig(
            run_dir=str(out_dir / "gepa"),
            max_metric_calls=options.max_evals,
            parallel=False,  # Harbor limits the concurrency inside each job.
            raise_on_exception=True,  # stop on InfraError instead of scoring 0
            # Reuse the score of a (candidate, task) pair that already ran, for
            # example the parent on a minibatch, or the pairs before a --resume.
            cache_evaluation=True,
        ),
        reflection=ReflectionConfig(
            reflection_lm=f"openai/{options.reflection_model}",
            reflection_lm_kwargs={"api_base": agent["base_url"], "api_key": api_key},
            reflection_minibatch_size=options.minibatch,
        ),
    )


class BestCandidateLog:
    """A gepa callback: shows each new best candidate while the search runs.

    GEPA calls on_valset_evaluated after each validation run, with
    is_best_program True when the candidate has the best validation score so
    far (the seed always at iteration 0). For such a candidate, the log gets
    one INFO record with the iteration, the candidate ID, the score and the
    full text, and `best_path` is overwritten with the text. So a stopped run
    keeps its best candidate so far. write_outputs() writes the final one.
    Other events change nothing.
    """

    def __init__(self, best_path: Path):
        self.best_path = best_path

    def on_valset_evaluated(self, event: Mapping[str, Any]) -> None:
        if not event["is_best_program"]:
            return
        text = next(iter(event["candidate"].values()))
        self.best_path.write_text(text)
        log.info(
            "New best candidate %s at iteration %d: validation score %.3f on %d/%d tasks. Saved to %s.\n%s",
            candidate_id(text),
            event["iteration"],
            event["average_score"],
            event["num_examples_evaluated"],
            event["total_valset_size"],
            self.best_path,
            text,
        )


def write_outputs(out_dir: Path, result: Any, best_file: str) -> Path:
    """Write summary.json and the best candidate. Return the path of the best candidate.

    `result` is a gepa GEPAResult: each of result.candidates is a dict with
    one value, the candidate text.
    """
    texts = [next(iter(candidate.values())) for candidate in result.candidates]
    summary = {
        "best": candidate_id(result.best_candidate),
        "candidates": [
            {"id": candidate_id(text), "val_score": score}
            for text, score in zip(texts, result.val_aggregate_scores)
        ],
    }
    (out_dir / "summary.json").write_text(json.dumps(summary, indent=1))
    best_path = out_dir / best_file
    best_path.write_text(result.best_candidate)
    return best_path


def _runner_options(options: SearchOptions) -> RunnerOptions:
    return RunnerOptions(
        with_messages=options.feedback is Feedback.TRAJECTORY,
        message_chars=options.feedback_chars,
    )
