"""Drift test: the GEPA optimizer configs must run the same agent, dataset and judge as the eval configs.

The GEPA search reads only the Harbor YAML files in optimization/configs/. A text that GEPA
tunes transfers to the eval only if the optimizer runs the same agent, dataset and judge
as the eval. Each failure message names the optimizer file and the field to update.

    optimization/configs/gepa_prompt_*.yaml  <->  configs/C_train_opencode_openrouter.yaml (Setup C, no skills)
    optimization/configs/gepa_skill_*.yaml   <->  configs/D_train.yaml (Setup D, with skills;
                                                  prompt: the base Setup C template)

Run: uv run --group optimize --with pytest pytest tests/test_optimizer_configs.py -q

Each test names the specification item it checks (OPTCFG_NN).
"""

from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
OPT_DIR = ROOT / "optimization" / "configs"

# optimizer file -> (eval file, substring of the eval agent model_name)
CASES = {
    "gepa_prompt_qwen.yaml": ("configs/C_train_opencode_openrouter.yaml", "qwen3.6"),
    "gepa_prompt_gpt_oss.yaml": ("configs/C_train_opencode_openrouter.yaml", "gpt-oss-120b"),
    "gepa_prompt_mistral.yaml": ("configs/C_train_opencode_openrouter.yaml", "mistral-small-3.2"),
    "gepa_skill_qwen.yaml": ("configs/D_train.yaml", "Qwen3.6"),
    "gepa_skill_gpt_oss.yaml": ("configs/D_train.yaml", "gpt-oss-120b"),
}
PROMPT_FILES = [f for f in CASES if f.startswith("gepa_prompt_")]
SKILL_FILES = [f for f in CASES if f.startswith("gepa_skill_")]

AGENT_KEYS = ["name", "model_name", "base_url", "model_api_key_name", "model_api_format",
              "resume_trajectory"]
# "environment" holds the agent base image overlay, which sets the tools in the task container.
JOB_KEYS = ["datasets", "verifier", "environment", "agent_timeout_multiplier",
            "agent_setup_timeout_multiplier"]


def load_optimizer(file: str) -> dict:
    path = OPT_DIR / file
    assert path.is_file(), f"{path.relative_to(ROOT)}: optimizer config file is missing"
    return yaml.safe_load(path.read_text())


def optimizer_agent(file: str) -> dict:
    agents = load_optimizer(file)["agents"]
    assert len(agents) == 1, f"{file}: agents must hold exactly 1 agent, found {len(agents)}"
    return agents[0]


def eval_agent(file: str) -> dict:
    """The agent of the eval config with the same model_name as the optimizer agent."""
    eval_file, model_part = CASES[file]
    agent = optimizer_agent(file)
    assert model_part in agent["model_name"], (
        f"{file}: field model_name must contain {model_part!r}, found {agent['model_name']!r}")
    eval_config = yaml.safe_load((ROOT / eval_file).read_text())
    matches = [a for a in eval_config["agents"] if a["model_name"] == agent["model_name"]]
    assert len(matches) == 1, (
        f"{file}: field model_name {agent['model_name']!r} must match exactly 1 agent "
        f"in {eval_file}, found {len(matches)}")
    return matches[0]


def kwargs_without_template(agent: dict) -> dict:
    kwargs = dict(agent.get("kwargs") or {})
    kwargs.pop("prompt_template_path", None)
    return kwargs


def strings(node):
    """Every string value in a YAML tree (mapping values and list items, recursively)."""
    if isinstance(node, str):
        yield node
    elif isinstance(node, dict):
        for value in node.values():
            yield from strings(value)
    elif isinstance(node, list):
        for item in node:
            yield from strings(item)


# ---------- every optimizer config ----------


@pytest.mark.parametrize("file", list(CASES))
def test_optimizer_config_has_exactly_one_agent_and_one_dataset(file):
    """OPTCFG_01: exactly 1 agent and exactly 1 dataset."""
    config = load_optimizer(file)
    assert len(config.get("agents") or []) == 1, f"{file}: field agents must hold exactly 1 agent"
    assert len(config.get("datasets") or []) == 1, (
        f"{file}: field datasets must hold exactly 1 dataset")


@pytest.mark.parametrize("file", list(CASES))
def test_optimizer_config_has_no_path_into_eval_configs_folder(file):
    """OPTCFG_02: no string value anywhere starts with "configs/"."""
    bad = [s for s in strings(load_optimizer(file)) if s.startswith("configs/")]
    assert bad == [], f"{file}: values point into the eval folder configs/: {bad}"


@pytest.mark.parametrize("file", list(CASES))
@pytest.mark.parametrize("key", AGENT_KEYS)
def test_optimizer_agent_field_equals_eval_agent_field(file, key):
    """OPTCFG_03: agent fields equal to the eval agent with the same model_name."""
    expected, actual = eval_agent(file).get(key), optimizer_agent(file).get(key)
    assert actual == expected, (
        f"{file}: field agents[0].{key} is {actual!r}, eval config has {expected!r}")


@pytest.mark.parametrize("file", list(CASES))
def test_optimizer_agent_kwargs_equal_eval_kwargs_without_prompt_template(file):
    """OPTCFG_04: kwargs equal, the key prompt_template_path excluded."""
    expected = kwargs_without_template(eval_agent(file))
    actual = kwargs_without_template(optimizer_agent(file))
    assert actual == expected, (
        f"{file}: field agents[0].kwargs (without prompt_template_path) is {actual!r}, "
        f"eval config has {expected!r}")


@pytest.mark.parametrize("file", list(CASES))
@pytest.mark.parametrize("key", JOB_KEYS)
def test_optimizer_top_level_field_equals_eval_config(file, key):
    """OPTCFG_05: datasets, verifier and timeout multipliers equal to the eval config."""
    eval_file = CASES[file][0]
    expected = yaml.safe_load((ROOT / eval_file).read_text()).get(key)
    actual = load_optimizer(file).get(key)
    assert actual == expected, f"{file}: field {key} is {actual!r}, {eval_file} has {expected!r}"


# ---------- prompt configs (Setup C) ----------


@pytest.mark.parametrize("file", PROMPT_FILES)
def test_prompt_optimizer_agent_has_no_skills(file):
    """OPTCFG_06: Setup C has no skills -> skills absent or empty."""
    skills = optimizer_agent(file).get("skills")
    assert not skills, f"{file}: field agents[0].skills must be absent or empty, found {skills!r}"


# ---------- skill configs (Setup D) ----------


@pytest.mark.parametrize("file", SKILL_FILES)
def test_skill_optimizer_agent_skills_equal_eval_skills(file):
    """OPTCFG_07: skills list equal to the eval agent list."""
    expected, actual = eval_agent(file).get("skills"), optimizer_agent(file).get("skills")
    assert actual == expected, (
        f"{file}: field agents[0].skills is {actual!r}, eval config has {expected!r}")


# The skill search runs with the base Setup C prompt. Setup D uses the optimised prompt of
# each model, which comes from a separate prompt search, so the two searches do not depend
# on each other.
SKILL_SEARCH_PROMPT = "configs/prompts/harness_prompt_setup_c.md.j2"


@pytest.mark.parametrize("file", SKILL_FILES)
def test_skill_optimizer_prompt_template_text_equals_base_setup_c_template_text(file):
    """OPTCFG_08: the prompt template file text equals the base Setup C template text."""
    actual_path = (optimizer_agent(file).get("kwargs") or {}).get("prompt_template_path")
    assert actual_path, f"{file}: field agents[0].kwargs.prompt_template_path is missing"
    actual_file = ROOT / actual_path
    assert actual_file.is_file(), (
        f"{file}: field agents[0].kwargs.prompt_template_path {actual_path!r} is not a file")
    assert actual_file.read_text() == (ROOT / SKILL_SEARCH_PROMPT).read_text(), (
        f"{file}: field agents[0].kwargs.prompt_template_path: text of {actual_path} "
        f"differs from {SKILL_SEARCH_PROMPT}; copy the base Setup C template")
