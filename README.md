# AI Scientist Eval

This repo runs agents on the [CS exam dataset](https://github.com/p17-AI-Scientist/ai-scientist-dataset) with [Harbor](https://docs.harborframework.com) and collects the results. It compares four setups. Each setup adds one component to the setup before it, so the score difference between two neighboring setups measures that one component:

| Setup | Name | What the agent gets |
|---|---|---|
| A | Bare model | The model alone: one call for each step (up to 3 more if a JSON answer is missing), no tools |
| B | Default harness | A + a harness with its default prompt: OpenCode v2, pi, or Qwen Code |
| C | Custom prompt | B (OpenCode v2 only) + a custom prompt template |
| D | Custom skills | C + custom skills |

All four setups share the following settings:

- **Dataset:** `p17-AI-Scientist/ai-scientist-dataset@v1.1.0`.
- **Models:** `gpt-oss-120b` and `Qwen3.6-35B-A3B`, both on the SwissAI endpoint. Each setup runs each of its harnesses with both models in one job.
- **Judge:** `GLM-5.3` grades the open-ended steps.
- Harbor runs each task 3 times for each model in Setup A, and once for each harness and model in Setups B, C and D.

A custom harness is not part of this repo.

This README is for team members who run the setups, tune the prompt and the skills, and analyze the results. You need to know how to use a shell, `uv`, and Docker.

## Getting started

Take the following steps once:

1. Install the pinned Harbor version and this package:

   ```shell
   uv sync
   ```

2. Check that you have access to the dataset repo. Harbor uses your git credentials. Enter a GitHub token when git asks for a password.

   ```shell
   git ls-remote https://github.com/p17-AI-Scientist/ai-scientist-dataset
   ```

3. Copy the `.env` file, and fill in `KEY` (the agent's API key) and `JUDGE_API_KEY` (the API key of the LLM judge):

   ```shell
   cp .env.example .env
   ```

4. Start Docker. If `docker` is not on your `PATH` (macOS Docker Desktop), add it:

   ```shell
   export PATH="$HOME/.docker/bin:$PATH"
   ```

5. Build the agent base image. The configs of Setups B, C and D need it. See [Agent base image](#agent-base-image).

   ```shell
   ./docker/agents/build.sh
   ```

## Project structure

The folders follow the flow of the project:

```
calibration/        1. Pick the LLM judge.
configs/            2. Run the setups: A_train.yaml ... D_test.yaml, and the prompts of Setup C.
docker/agents/         Base image of the task containers, with all agents installed (Setups B, C, D).
agents/                Setup A agents (bare_llm/ and multistep_llm/ packages).
skills/                Setup D skills.
optimization/       3. Tune the Setup C prompt and the Setup D skills on the dev split.
  gepa_search/         GEPA search: prompt.py and skill.py (command and candidate kind), core/ shared code.
  harbor_io/           Runs each candidate as a Harbor job.
  configs/             Harbor configs of the GEPA search (not the eval configs).
scoring/               Score rule: exam points of a step, maximum points of a task (for optimization/ and analysis/).
analysis/           4. Analyze and report the results.
  report.py            Exam points, std, tokens, per-exam scores, and setup deltas.
  trace_*              Inputs to `harbor analyze`.
  results/             Committed result tables.
tests/                 Unit tests.
```

## Run a setup

Each setup has two config files in `configs/`. Each file holds the harnesses, the two models, the tasks, and the judge, so you give Harbor only one file:

| Setup | Train config (dev split) | Test config (test split) |
|---|---|---|
| A | `A_train.yaml` | `A_test.yaml` |
| B | `B_train.yaml` | `B_test.yaml` |
| C | `C_train.yaml` | `C_test.yaml` |
| D | `D_train.yaml` | `D_test.yaml` |

```shell
uv run harbor run -y --env-file .env -c configs/B_train.yaml
```

`--env-file .env` gives Harbor the API keys from `.env`.

Use the two splits as follows:

- **Train config (dev split):** tune the prompt and the skills, and analyze the failures. See [Train on the dev split](#train-on-the-dev-split).
- **Test config (test split):** run each setup once, after you froze its prompt and its skills. Do not tune on test results, and do not read test tasks.

Harbor writes the results to `jobs/<job name>/`. Each config sets a job name, for example `setup-b-train`. A second run with the same job name continues the first job. To start a new job, give `--job-name`.

Open the results, and print the scores for each harness and model, with the following commands:

```shell
uv run harbor view jobs
uv run python -m analysis.report jobs/setup-b-train
```

### Agent base image

The configs of Setups B, C and D do not install the agents in each trial. The image of `docker/agents/` contains OpenCode, `pi` and `qwen-code`, with Node.js 22, `curl`, `git` and the C compiler tools. The `environment.extra_docker_compose` key of the configs adds `docker/agents/compose.yaml`. With this file, Docker uses the image in place of `ubuntu:24.04`, the base of the task Dockerfiles. The rest of each task Dockerfile is unchanged, for example the copy of the task pictures.

The image has two effects:

- The installation step of a trial takes less than 1 second, in place of about 21 to 57 seconds.
- All agents have the same tools in the container. Before, only the OpenCode installation added `git` and the compiler tools.

Results of runs without the image are thus not comparable with new results. For this reason, the Setup B configs have new job names: `setup-b-train-v2` and `setup-b-test-v2`.

To change an agent version, change it in `docker/agents/build.sh` and in `configs/`. Then change the image tag in `docker/agents/compose.yaml`, and build the image again. `tests/test_setups.py` checks that the three files have the same versions. `pi` has `skip_install: true`, because Harbor does not find its copy in the image without it.

## Setup A: bare model

`agents/multistep_llm/` sends the instruction of each step to the model in one call, with no tools. The agent writes the reply to the answer file that the instruction names, for example `/app/answers/A.json`. For a `.json` answer file, the agent writes the JSON in the reply (a reply often explains the answer first). If the reply has no JSON, or JSON without the top-level keys of the shape that the instruction shows (for example `{"answer": "B"}` in place of `{"selected": ["B"]}`), the agent asks the model again for the JSON only, in that shape, at most 3 times (option `max_json_followups`; `0` turns this off). Later steps do not see these follow-ups. For later steps of a task, the agent also sends the earlier instructions and replies, so the model sees the whole problem.

```shell
uv run harbor run -y --env-file .env -c configs/A_train.yaml
```

The `steps/<step>/agent/` folder of each step holds the following files:

- `instruction.md`, `response.md`, and `reasoning.md`
- The answer file that the agent wrote
- `llm_call.json`
- `messages.json`, the message history up to that step
- `trajectory.json`, which `harbor view` shows. The viewer marks the messages of earlier steps as copied context.

## Setup B: default harness

Setup B runs two of Harbor's built-in harnesses, each with its default prompt:

- `opencode-v2`: OpenCode v2. Setups C and D use this harness only.
- `pi`: the pi coding agent.

The agents must not use the web. The config blocks web access in two ways:

| Harness | Prompt template | Web tools turned off |
|---|---|---|
| `opencode-v2` | `configs/prompts/no_web_prompt_setup_b.md.j2` | `websearch`, `webfetch` (`kwargs.disable_web_search`). Setups C and D turn them off too. |
| `pi` | `configs/prompts/no_web_prompt_setup_b.md.j2` | None: pi has no web tools. |

The bash tool of each harness can still reach the network, because the agents need it to call the model API. Only the prompt forbids web access through bash.

The config pins the version of each harness, because Harbor otherwise installs the latest version. Setup B has 2 harnesses, so it runs 2 times as many trials as Setups C and D.

```shell
uv run harbor run -y --env-file .env -c configs/B_train.yaml
```

To compare Setup C with Setup B, use the `opencode-v2` rows of the Setup B report.

## Setup C: custom prompt

Setup C adds a prompt template. Harbor wraps the instruction of each step in the template, at `{{ instruction }}`. The config sets the template in `kwargs.prompt_template_path`.

```shell
uv run harbor run -y --env-file .env -c configs/C_train.yaml
```

The current template, `configs/prompts/harness_prompt_setup_c.md.j2`, is a copy of the baselines prompt. It is a placeholder until the prompt search gives a better template. See [Search for a prompt or a skill](#search-for-a-prompt-or-a-skill).

Freeze each prompt version. Follow these rules:

1. Save a new template as a new file, for example `exam_v1.md.j2`.
2. Put the new file in the Setup C configs and in the Setup D configs, for both models.
3. Never edit a template after a measured run used it.

## Setup D: custom skills

Setup D adds skills. A skill is a folder with a `SKILL.md` file and, optionally, scripts. Harbor copies each skill folder into the sandbox, and OpenCode puts it into its skills folder. The agent reads the `description` line of each skill and decides when to load the skill.

```shell
uv run harbor run -y --env-file .env -c configs/D_train.yaml
```

The `skills/` folder has the following skills:

| Skill | What it does | Script |
|---|---|---|
| `exam-answering` | Gives a procedure for each question part: read, plan, solve, self-check, and write the answer file in the exact format | `scripts/check_answer.py` finds a missing or empty answer file, JSON that does not parse, a wrong top-level key, and labels or choices that are not in the question. |
| `calculator` | Does exact and numeric calculations with the Python standard library | `scripts/calc.py` does fractions, combinatorics, probability distributions, statistics, number theory, bits, and IP networks. It runs no imports and reads no files. |

The calculator is the code tool of the agent. It is a skill, not a harness change, so Setup D keeps the default harness.

The skills are general. They must not contain facts about a subject, a question, or an answer. The skills will move to the skill repo when the team releases it. For final runs, pin a released version, for example `p17-AI-Scientist/ai-scientist-skill@v0.1.0`.

After a run, check in `trajectory.json` that the agent loaded each skill. In the first smoke run on one dev task, the agent loaded `calculator`, but it did not load `exam-answering`.

## Train on the dev split

The dev split is the only data for tuning. The prompt search and the skill search divide the dev tasks into two sets:

- **Train tasks:** the reflection model sees the scores and the agent messages of these tasks, and writes new candidates.
- **Validation tasks:** the search scores each candidate on these tasks. By default, the validation set is the last third of the tasks of each subject. Give `--val-tasks` to choose other tasks.

The test split stays out of the tuning. Take the following steps for each component:

1. Run the setup before the component on the train config, for example `B_train.yaml` before you search for a prompt. The `opencode-v2` rows of this run give the reference score.
2. Run the search on the dev split with one model. See [Search for a prompt or a skill](#search-for-a-prompt-or-a-skill).
3. Read the best text, and freeze it as a new file.
4. Put the new file in the train config and the test config of the setup, for both models.
5. Run the train config of the setup: all dev tasks, both models, 3 samples. Compare the score with the reference score from step 1.
6. If the score is better for both models, keep the component. Then go on to the next component.

Do the components in ladder order: first the prompt (Setup C), then the skills (Setup D). Run the test configs only after you froze all components.

The search uses one model, but the frozen text goes to both models. Step 5 shows whether the text helps the other model too. A search on gpt-oss-120b can give a different text than a search on Qwen. If the two models need different texts, the team must decide this before the test runs.

## Search for a prompt or a skill

`optimization/gepa_search/` uses [GEPA](https://github.com/gepa-ai/gepa) to search for a better text. It has one command for each kind of text:

- **A prompt template (Setup C):** `optimization.gepa_search.prompt`. Give `--seed` with the start template.
- **The `SKILL.md` text of one skill (Setup D):** `optimization.gepa_search.skill`. Give `--skill` with the skill folder. The scripts of the skill, the other skills, and the Setup C prompt stay the same.

The script is adapted from the [harbor-cookbook GEPA recipe](https://github.com/harbor-framework/harbor-cookbook/tree/main/harbor_cookbook/gepa). It runs one Harbor job for each candidate. The search reads its own Harbor configs in `optimization/configs/`, never the eval configs in `configs/`, so an edit of an eval config cannot change a search. Each search config has 1 agent:

| Search | Qwen3.6 | gpt-oss-120b |
|---|---|---|
| Prompt (Setup C) | `gepa_prompt_qwen.yaml` | `gepa_prompt_gpt_oss.yaml` |
| Skill (Setup D) | `gepa_skill_qwen.yaml` | `gepa_skill_gpt_oss.yaml` |

`gepa_prompt_gpt_oss.yaml` searches on `dev-hard`: the 18 dev problems of the 3 exams in the difficulty group "hard". Its `gepa` section sets the seed, the run name and the validation tasks, so the command needs only `-c`.

The skill configs use `optimization/configs/prompts/harness_prompt_setup_c.md.j2`, a copy of the frozen Setup C prompt. `tests/test_optimizer_configs.py` checks that the agent, the dataset, the judge, the skills and the frozen prompt of each search config are the same as in `configs/C_train.yaml` or `configs/D_train.yaml`. If you change one of these in an eval config, change the search configs too, or the test fails.

A search config can hold a top-level `gepa` section with the keys `seed` (the start candidate), `run_name` (the output folder under `jobs/gepa/`), `val_tasks` (the list of validation tasks), `exclude_tasks` (tasks in neither set) and `reflection_model` (the model ID of the reflection model on the agent's endpoint; default `RCP-AIaaS/Qwen/Qwen3.5-397B-A17B` on SwissAI). The prompt search configs run on OpenRouter, with the same agents and judge as `configs/C_train_opencode_openrouter.yaml`. The search removes the section before Harbor reads the config. The options `--seed`, `--run-name`, `--val-tasks` and `--reflection-model` override these values. With neither, the prompt search stops (no seed), the skill search starts from the skill's `SKILL.md`, the run name is `gepa-<time>`, and the validation set is all tasks of every third exam.

In a prompt search, each candidate replaces the prompt of the config. The search runs each task once for each candidate, not 3 times. The score of a trial is its exam points divided by the maximum points of the task.

Search for a prompt:

```shell
uv run --group optimize --env-file .env python -m optimization.gepa_search.prompt \
  -c optimization/configs/gepa_prompt_qwen.yaml \
  --seed configs/prompts/harness_prompt_setup_c.md.j2 --max-evals 30
```

Search for the text of one skill:

```shell
uv run --group optimize --env-file .env python -m optimization.gepa_search.skill \
  -c optimization/configs/gepa_skill_qwen.yaml \
  --skill skills/exam-answering --max-evals 30
```

Search the prompt first. Freeze it, and then search the skills.

The search works as follows:

- **Tasks:** use a train config only. Add `--dry-run` to see the train tasks and the validation tasks before a run.
- **Budget:** `--max-evals` counts trials, not candidates. One trial is one task with all its steps. 30 trials take some hours. GEPA checks the budget only between iterations, so a run can use some more trials.
- **Infrastructure failures:** if a trial fails before Harbor grades any step, for example because the agent install fails, the trial runs again in a new job, `<job>-retry<n>`, up to 2 times. If the trial still fails, the search stops. Such a failure must not count as 0 points for the candidate.
- **Reflection model:** the reflection model (default `Qwen3.5-397B-A17B`) uses the agent's endpoint and key. It gets the step scores and the agent's own messages (`--feedback trajectory`). It never gets the verifier output, because the judge text can quote the reference solution.
- **Progress:** `uv run --group optimize python -m optimization.gepa_search.status <run name>` prints one table: the seed, each finished iteration (parent and proposal train sums, validation score, result, changed task scores), and the running trials with their step. It reads only the run folder, so it works while the search runs.
- **Output:** the script writes to `jobs/gepa/<run name>/`:
  - `best_prompt.md.j2` (prompt search) or `best_SKILL.md` (skill search): the best candidate so far. Each new best also goes to the log, with its validation score and full text.
  - `summary.json`, the validation score of each candidate
  - `history.json`, each trial
  - `templates/` or `skills/`, each candidate
  - `jobs/`, the Harbor jobs

The best score comes from 1 sample for each validation task. Before you use the best text, take the following steps:

1. Read the text. It must not contain facts about a question or an answer.
2. Save it as a new file, as described in [Setup C](#setup-c-custom-prompt).
3. Run the train config of the setup, and compare it with the setup before it. See [Train on the dev split](#train-on-the-dev-split).

## Analyze failed trials

`harbor analyze` gives each trial to an AI agent. The analyzer assigns the lost points to one cause: model, skill, harness, infrastructure, or grading/task. The rubric is `analysis/trace_rubric.toml`, and the prompt is `analysis/trace_prompt.txt`.

`harbor analyze` has no `--env-file` option, and the command uses `$KEY`. Thus the first line exports the variables of `.env` to the shell.

```shell
set -a; . ./.env; set +a
uv run harbor analyze jobs/<job> --failing \
  -r analysis/trace_rubric.toml \
  -p analysis/trace_prompt.txt \
  -a opencode-v2 \
  -m swissai/RCP-AIaaS/Qwen/Qwen3.6-35B-A3B \
  --ak version=2.4.5 \
  --ak 'opencode_config={"providers":{"swissai":{"package":"@opencode/ai/providers/openai-compatible","settings":{"baseURL":"https://api.swissai.svc.cscs.ch/v1","apiKey":"{env:KEY}"}}}}' \
  --ae "KEY=$KEY" \
  --ek auto_mounting=true
```

Harbor writes an `analysis.json` file for each analyzed trial, and replaces any earlier file. Open the analysis in the Analysis tab of the trial in `uv run harbor view jobs`.

Note the following points:

- Use OpenCode v2 as the analyzer. With OpenCode 1.19.5, every run that we checked exited with code 1, and Harbor rejected the analysis.
- OpenCode v2 reads its provider settings from `providers`, with `package` and `settings`. It does not read the v1 keys `provider`, `npm`, and `options`.
- `--ek auto_mounting=true` creates `/logs`, which the image of the analyzer does not have.
- The analyzer can read the solution of the task. Analyze dev trials only, and do not copy the analysis into skills or test-split work.
- Check the verdicts against hand-labeled failures before you trust them.

## Tests

Run the unit tests with the following command:

```shell
uv run python -m unittest discover tests
```

The tests cover the following:

- `tests/test_setups.py`: the setup configs differ only in the component that each setup adds, each harness runs both models, and the train and test configs differ only in the tasks.
- `tests/test_skill_scripts.py`: `calc.py` and `check_answer.py`.
- `tests/test_targets.py`: a skill candidate of the optimizer replaces the skill of the same name.

## Judge calibration

[`calibration/`](calibration/README.md) compares candidate LLM judges with reference grades. It uses the grading code of the tasks. The setups use `GLM-5.3` as the judge. `calibration/judges.toml` lists it as `glm_5p3`, but `calibration/results/` has no results for it yet.

## Earlier results

[`analysis/results/baselines_core_dev_dev.md`](analysis/results/baselines_core_dev_dev.md) has the results of an earlier experiment, before setups A to D. It used the `core-dev-dev` subset of the HF dataset `ksych/eth-exam-bench-vis`, OpenCode 1.19.5, and the `Qwen3.8-27B` judge. Its configs are in git history at commit `a598e03`.
