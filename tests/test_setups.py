"""Check that the setup configs differ only in the component that each setup adds.

    A  configs/A_{train,test}.yaml   bare-llm: the model alone
    B  configs/B_{train,test}.yaml   + a harness: opencode-v2, pi, and a no-web-search template
    C  configs/C_{train,test}.yaml   opencode-v2 of B, with an optimised exam template for each model in place of the B template
    D  configs/D_{train,test}.yaml   + skills

Each file holds the agents (each harness with each model), the tasks, and the
judge. Harbor appends the `agents` lists of several -c files, so a setup file
cannot extend the file of the setup before it. Each file is a full copy, and
this test keeps the copies in step. Run: uv run python -m unittest discover tests
"""

import copy
import re
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
SETUPS = "ABCD"
SPLITS = {"train": "dev-hard", "test": "test"}
MODELS = {"Qwen3.6-35B-A3B", "gpt-oss-120b"}
HARNESSES = {
    "A": ["bare-llm"],
    "B": ["opencode-v2", "pi"],
    "C": ["opencode-v2"],
    "D": ["opencode-v2"],
}
# The run settings that must be the same in all setups (GREEN_DOC "Benchmark").
# n_samples is not shared: A runs 3 samples, B, C and D run 1.
SHARED_JOB_KEYS = ["agent_timeout_multiplier", "agent_setup_timeout_multiplier", "n_concurrent_trials", "verifier"]
SHARED_AGENT_KEYS = ["base_url", "model_api_key_name", "model_api_format", "resume_trajectory"]


def load(setup: str, split: str = "train") -> dict:
    return yaml.safe_load((ROOT / f"configs/{setup}_{split}.yaml").read_text())


def all_configs() -> list[dict]:
    return [load(s, split) for s in SETUPS for split in SPLITS]


def model(agent: dict) -> str:
    """The model name without the provider prefix (swissai/ or openai/)."""
    return agent["model_name"].rsplit("/", 1)[-1]


def without(config: dict, *path: str) -> dict:
    """A copy of the config without agents[i].<path> in each agent. Empty kwargs count as no kwargs."""
    config = copy.deepcopy(config)
    for agent in config["agents"]:
        node = agent
        for key in path[:-1]:
            node = node[key]
        del node[path[-1]]
        if agent.get("kwargs") == {}:
            del agent["kwargs"]
    return config


def jobless(config: dict) -> dict:
    """A copy without job_name, which names the setup and the split."""
    config = copy.deepcopy(config)
    config.pop("job_name", None)
    return config


class SetupLadderTest(unittest.TestCase):
    def test_run_settings_are_the_same(self):
        configs = all_configs()
        for key in SHARED_JOB_KEYS:
            self.assertEqual(len({repr(c.get(key)) for c in configs}), 1, key)
        for key in SHARED_AGENT_KEYS:
            self.assertEqual(len({repr(a.get(key)) for c in configs for a in c["agents"]}), 1, key)

    def test_each_harness_runs_each_model(self):
        for setup in SETUPS:
            agents = load(setup)["agents"]
            pairs = [(a["name"], model(a)) for a in agents]
            self.assertEqual(len(pairs), len(set(pairs)), f"{setup}: an agent is listed twice")
            self.assertEqual(set(pairs), {(h, m) for h in HARNESSES[setup] for m in MODELS}, setup)

    def test_three_samples_and_the_glm_judge(self):
        config = load("A")
        self.assertEqual(config["n_samples"], 3)
        self.assertIn("GLM-5.3", config["verifier"]["env"]["JUDGE_MODEL"])

    def test_installed_harnesses_are_pinned(self):
        for config in all_configs():
            for agent in config["agents"]:
                if agent["name"] != "bare-llm":
                    self.assertTrue((agent.get("kwargs") or {}).get("version"), f"{agent['name']} has no version")

    def test_agents_come_from_the_base_image(self):
        """The image of docker/agents/ has the agent versions of the configs, and B, C, D use it.

        Without the image, Harbor installs each agent in the trial, and the
        installation of opencode-v2 adds more tools than the one of pi and qwen-coder.
        """
        build = (ROOT / "docker/agents/build.sh").read_text()
        image_versions = {
            "opencode-v2": re.search(r"^readonly OPENCODE_VERSION=(\S+)", build, re.M)[1],
            "pi": re.search(r"^readonly PI_VERSION=(\S+)", build, re.M)[1],
            "qwen-coder": re.search(r"^readonly QWEN_CODE_VERSION=(\S+)", build, re.M)[1],
        }
        tag = "ai-scientist-eval/agents:opencode-{opencode-v2}-pi-{pi}-qwen-{qwen-coder}"
        for name, version in image_versions.items():
            tag = tag.replace("{" + name + "}", version)
        self.assertIn(f"docker-image://{tag}", (ROOT / "docker/agents/compose.yaml").read_text())
        for setup in "BCD":
            for split in SPLITS:
                config = load(setup, split)
                where = f"{setup}_{split}"
                self.assertEqual(
                    config["environment"]["extra_docker_compose"], ["docker/agents/compose.yaml"], where
                )
                for agent in config["agents"]:
                    kwargs = agent["kwargs"]
                    self.assertEqual(kwargs["version"], image_versions[agent["name"]], where)
                    # opencode-v2 finds its pinned version in the image; pi and qwen-coder do not.
                    self.assertEqual(kwargs.get("skip_install", False), agent["name"] != "opencode-v2", where)

    def test_c_is_opencode_v2_of_b_with_its_own_prompt(self):
        b = load("B")
        b["agents"] = [a for a in b["agents"] if a["name"] == "opencode-v2"]
        c = load("C")
        prompts = {a["kwargs"]["prompt_template_path"] for a in load("B")["agents"]}
        self.assertEqual(len(prompts), 1, "B: every agent gets the same prompt")
        # C may give each model its own optimised prompt, so C has no such check.
        # C replaces the B template, so compare the two setups without either template.
        self.assertEqual(
            jobless(without(c, "kwargs", "prompt_template_path")),
            jobless(without(b, "kwargs", "prompt_template_path")),
        )

    def test_d_is_c_plus_skills(self):
        d = load("D")
        skills = {tuple(a["skills"]) for a in d["agents"]}
        self.assertEqual(len(skills), 1, "every model gets the same skills")
        self.assertEqual(jobless(without(d, "skills")), jobless(load("C")))

    def test_train_and_test_differ_only_in_the_tasks(self):
        for setup in SETUPS:
            train, test = load(setup, "train"), load(setup, "test")
            self.assertEqual([d["name"] for d in train["datasets"]], [SPLITS["train"]], setup)
            self.assertEqual([d["name"] for d in test["datasets"]], [SPLITS["test"]], setup)
            for config in (train, test):
                for dataset in config["datasets"]:
                    del dataset["name"]
            self.assertEqual(jobless(train), jobless(test), setup)

    def test_files_exist(self):
        for setup in "BCD":
            for agent in load(setup)["agents"]:
                prompt = ROOT / agent["kwargs"]["prompt_template_path"]
                self.assertTrue(prompt.is_file(), prompt)
                self.assertEqual(prompt.read_text().count("{{ instruction }}"), 1, prompt)
        for entry in load("D")["agents"][0]["skills"]:
            skill_md = ROOT / entry / "SKILL.md"
            self.assertTrue(skill_md.is_file(), skill_md)
            name = re.search(r"^name:\s*(\S+)", skill_md.read_text(), re.M)
            self.assertIsNotNone(name, f"{skill_md}: no 'name:' in the front matter")
            self.assertEqual(name.group(1), Path(entry).name, "the skill name must be the folder name")
        for agent in load("A")["agents"]:
            system_prompt = ROOT / agent["kwargs"]["system_prompt_path"]
            self.assertTrue(system_prompt.is_file(), system_prompt)
            module = ROOT / agent["import_path"].split(":")[0].replace(".", "/")
            # The module is a file (x.py) or a package (x/__init__.py).
            self.assertTrue(
                module.with_suffix(".py").is_file() or (module / "__init__.py").is_file(), module
            )


if __name__ == "__main__":
    unittest.main()
