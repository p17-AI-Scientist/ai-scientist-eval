"""Merge the Harbor YAML configs, and list and split the tasks of the config."""

import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from harbor.cli.config_sources import load_config_sources

# Private names: they keep the merge rules the same as `harbor run`. Check them
# after each Harbor upgrade.
from harbor.cli.jobs import _APPEND_CONFIG_PATHS, _EXCLUSIVE_CONFIG_GROUPS
from harbor.models.job.config import JOB_CONFIG_MIGRATOR, DatasetConfig


def load_job_config(sources: list[str], model: str | None = None) -> dict[str, Any]:
    """Merge the YAML configs with the same rules as `harbor run -c ... -c ...`.

    The C and D configs have one agent for each model. `model` keeps only the
    agent whose model_name contains it. Stops if the result has more or less
    than 1 agent or 1 dataset, or if the agent has no endpoint.

    The prompt search replaces the agent's prompt_template_path with each
    candidate. The skill search keeps it (the frozen Setup C prompt).
    """
    config = load_config_sources(
        sources,
        append_paths=_APPEND_CONFIG_PATHS,
        exclusive_groups=_EXCLUSIVE_CONFIG_GROUPS,
        migrate_layer=lambda layer: JOB_CONFIG_MIGRATOR.upgrade(layer, stamp_version=False),
    )
    agents = config.get("agents") or []
    if model:
        agents = [a for a in agents if model in (a.get("model_name") or "")]
        config["agents"] = agents
    if len(agents) != 1:
        found = ", ".join(f"{a.get('name')} {a.get('model_name')}" for a in agents) or "none"
        raise SystemExit(
            f"The configs give {len(agents)} agents ({found}). Give configs with exactly 1 "
            "agent, or a model filter that matches exactly 1 agent."
        )
    if len(config.get("datasets") or []) != 1:
        raise SystemExit("Give configs with exactly 1 dataset.")
    agent = agents[0]
    if not agent.get("base_url") or not agent.get("model_api_key_name"):
        raise SystemExit("The agent config must set base_url and model_api_key_name.")
    return config


# Top-level section of a search config that Harbor does not know. It holds the
# search settings that belong to the config, so the command needs fewer options.
SEARCH_SECTION = "gepa"


@dataclass(frozen=True)
class SearchSection:
    """The `gepa` section of a search config. None: the config does not set the value.

    Each command-line option of the same name overrides its value.

    Attributes:
        val_tasks: The validation task names, in the given order (--val-tasks).
        seed: The start candidate file, relative to the working folder (--seed).
        run_name: The output folder name under jobs/gepa/ (--run-name).
        exclude_tasks: Tasks that are in neither the train set nor the
            validation set, in the given order. No command-line option. Use it
            for tasks whose score does not change with the candidate, for
            example a task that every candidate fails in the same way: such a
            task costs trials and gives the search no information.
        reflection_model: The model ID of the reflection model on the agent's
            endpoint (--reflection-model).
    """

    val_tasks: list[str] | None = None
    seed: Path | None = None
    run_name: str | None = None
    exclude_tasks: list[str] | None = None
    reflection_model: str | None = None


def pop_search_section(config: dict[str, Any]) -> SearchSection:
    """Remove the `gepa` section from `config` in place, and return its values.

    Harbor never sees the section: run_search calls this before the config
    reaches Harbor.

    Returns:
        A new SearchSection. No section, an empty section or a null value
        gives None for the field. val_tasks is a new list.

    Raises:
        SystemExit: The section is not a mapping or has a key other than
            val_tasks, seed, run_name, exclude_tasks and reflection_model; val_tasks or
            exclude_tasks is not a non-empty list of non-empty strings; seed or
            reflection_model is not a non-empty string; run_name is not a
            non-empty string or holds "/".
    """
    section = config.pop(SEARCH_SECTION, None)
    if section is None:
        return SearchSection()
    if not isinstance(section, dict):
        raise SystemExit(f"The config section {SEARCH_SECTION} must be a mapping, found {type(section).__name__}.")
    unknown = sorted(set(section) - {"val_tasks", "seed", "run_name", "exclude_tasks", "reflection_model"})
    if unknown:
        raise SystemExit(
            f"The config section {SEARCH_SECTION} has unknown keys {unknown}. "
            "The keys are val_tasks, seed, run_name, exclude_tasks and reflection_model."
        )
    val_tasks, seed, run_name = section.get("val_tasks"), section.get("seed"), section.get("run_name")
    exclude_tasks = section.get("exclude_tasks")
    for key, names in (("val_tasks", val_tasks), ("exclude_tasks", exclude_tasks)):
        if names is not None and (
            not isinstance(names, list) or not names or not all(isinstance(n, str) and n for n in names)
        ):
            raise SystemExit(f"{SEARCH_SECTION}.{key} must be a non-empty list of task names, found {names!r}.")
    if seed is not None and not (isinstance(seed, str) and seed):
        raise SystemExit(f"{SEARCH_SECTION}.seed must be a file path, found {seed!r}.")
    reflection_model = section.get("reflection_model")
    if reflection_model is not None and not (isinstance(reflection_model, str) and reflection_model):
        raise SystemExit(f"{SEARCH_SECTION}.reflection_model must be a model ID, found {reflection_model!r}.")
    if run_name is not None and not (isinstance(run_name, str) and run_name and "/" not in run_name):
        raise SystemExit(f"{SEARCH_SECTION}.run_name must be a folder name without '/', found {run_name!r}.")
    return SearchSection(
        val_tasks=list(val_tasks) if val_tasks is not None else None,
        seed=Path(seed) if seed is not None else None,
        run_name=run_name,
        exclude_tasks=list(exclude_tasks) if exclude_tasks is not None else None,
        reflection_model=reflection_model,
    )


def agent_of(config: dict[str, Any]) -> dict[str, Any]:
    return config["agents"][0]


async def resolve_task_names(config: dict[str, Any]) -> list[str]:
    """Task names (folder names) of the dataset, after its task_names filter."""
    dataset = DatasetConfig.model_validate(config["datasets"][0])
    names = sorted(Path(task.path).name for task in await dataset.get_task_configs())
    if not names:
        raise SystemExit("The config gives no tasks.")
    return names


def exam_of(task: str) -> str:
    """The exam of a task: its name without the part number. network_security-hs14-p10 -> network_security-hs14"""
    return re.sub(r"-p\d+(-.*)?$", "", task)


def split_tasks(
    names: list[str], val_names: list[str] | None, exclude: list[str] | None = None
) -> tuple[list[str], list[str]]:
    """Train and validation tasks, in the order of `names`.

    The tasks in `exclude` are in neither set. The default split below is made
    after the exclusion.

    Raises:
        SystemExit: A name in `val_names` or `exclude` is not in `names`, or
            a task is in both `val_names` and `exclude`.

    By default, the validation tasks are all tasks of every third exam: the
    3rd, 6th, ... exam in name order (see exam_of). So no exam has tasks in
    both sets, and the validation score measures how a candidate works on
    exams that the reflection model never saw. With fewer than 3 exams, the
    validation set is empty.

    Not chosen: the last task of each exam as validation. It covers every
    subject, but each validation task shares its exam with training tasks.
    """
    if exclude:
        unknown = sorted(set(exclude) - set(names))
        if unknown:
            raise SystemExit(f"Unknown excluded tasks: {unknown}")
        both = sorted(set(exclude) & set(val_names or []))
        if both:
            raise SystemExit(f"Tasks are both validation tasks and excluded: {both}")
        names = [n for n in names if n not in exclude]
    if val_names:
        unknown = sorted(set(val_names) - set(names))
        if unknown:
            raise SystemExit(f"Unknown validation tasks: {unknown}")
        return [n for n in names if n not in val_names], list(val_names)
    val_exams = sorted({exam_of(name) for name in names})[2::3]
    return (
        [n for n in names if exam_of(n) not in val_exams],
        [n for n in names if exam_of(n) in val_exams],
    )
