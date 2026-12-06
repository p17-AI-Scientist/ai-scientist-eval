# AI Scientist Eval

This repo runs agents on the [CS exam dataset](https://github.com/p17-AI-Scientist/ai-scientist-dataset) with [Harbor](https://docs.harborframework.com) and collects the results. It compares four setups. Each setup adds one component to the setup before it, so the score difference between two neighboring setups measures that one component:

| Setup | Name | What the agent gets |
|---|---|---|
| A | Bare model | The model alone: one call for each step, no tools |
| B | Default harness | A + the OpenCode v2 harness, with its default prompt |
| C | Custom prompt | B + a custom prompt template |
| D | Custom skills | C + custom skills |

All four setups share the following settings:

- **Dataset:** `p17-AI-Scientist/ai-scientist-dataset@v0.2.0`.
- **Models:** `Qwen3.6-35B-A3B` and `DeepSeek-V4.1-Flash`, both on the SwissAI endpoint. Each setup runs both models in one job.
- **Judge:** `GLM-5.3` grades the open-ended steps.
- Harbor runs each task 3 times for each model.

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

## Run a setup

Each setup has two config files in `configs/setups/`. Each file holds the two models, the tasks, and the judge, so you give Harbor only one file:

| Setup | Train config (dev split) | Test config (test split) |
|---|---|---|
| A | `A_train.yaml` | `A_test.yaml` |
| B | `B_train.yaml` | `B_test.yaml` |
| C | `C_train.yaml` | `C_test.yaml` |
| D | `D_train.yaml` | `D_test.yaml` |

```shell
set -a; . ./.env; set +a
uv run harbor run -y -c configs/setups/B_train.yaml
```

Use the two splits as follows:

- **Train config (dev split):** tune the prompt and the skills, and analyze the failures. See [Train on the dev split](#train-on-the-dev-split).
- **Test config (test split):** run each setup once, after you froze its prompt and its skills. Do not tune on test results, and do not read test tasks.

Harbor writes the results to `jobs/`. Open them with the following command:

```shell
uv run harbor view jobs
```

## Setup A: bare model

`ai_scientist_eval/agents/bare_llm.py` sends the instruction of each step to the model in one call, with no tools. The agent writes the reply to the answer file that the instruction names, for example `/app/answers/A.json`. For later steps of a task, the agent also sends the earlier instructions and replies, so the model sees the whole problem.

```shell
uv run harbor run -y -c configs/setups/A_train.yaml
```

The `steps/<step>/agent/` folder of each step holds the following files:

- `instruction.md`, `response.md`, and `reasoning.md`
- The answer file that the agent wrote
- `llm_call.json`
- `messages.json`, the message history up to that step
- `trajectory.json`, which `harbor view` shows. The viewer marks the messages of earlier steps as copied context.

## Setup B: default harness

Setup B uses Harbor's built-in `opencode-v2` agent with its default prompt. The config pins OpenCode to version 2.4.5, because Harbor otherwise installs the latest 2.x version.

```shell
uv run harbor run -y -c configs/setups/B_train.yaml
```

## Setup C: custom prompt

Setup C adds a prompt template. Harbor wraps the instruction of each step in the template, at `{{ instruction }}`. The config sets the template in `kwargs.prompt_template_path`.

```shell
uv run harbor run -y -c configs/setups/C_train.yaml
```

The current template, `configs/prompts/exam_v0.md.j2`, is a copy of the baselines prompt. It is a placeholder until the prompt search gives a better template. See [Search for a prompt or a skill](#search-for-a-prompt-or-a-skill).

Freeze each prompt version. Follow these rules:

1. Save a new template as a new file, for example `exam_v1.md.j2`.
2. Put the new file in the Setup C configs and in the Setup D configs, for both models.
3. Never edit a template after a measured run used it.

## Setup D: custom skills

Setup D adds skills. A skill is a folder with a `SKILL.md` file and, optionally, scripts. Harbor copies each skill folder into the sandbox, and OpenCode puts it into its skills folder. The agent reads the `description` line of each skill and decides when to load the skill.

```shell
uv run harbor run -y -c configs/setups/D_train.yaml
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

1. Run the setup before the component on the train config, for example `B_train.yaml` before you search for a prompt. This run gives the reference score.
2. Run the search on the dev split with one model. See [Search for a prompt or a skill](#search-for-a-prompt-or-a-skill).
3. Read the best text, and freeze it as a new file.
4. Put the new file in the train config and the test config of the setup, for both models.
5. Run the train config of the setup: all dev tasks, both models, 3 samples. Compare the score with the reference score from step 1.
6. If the score is better for both models, keep the component. Then go on to the next component.

Do the components in ladder order: first the prompt (Setup C), then the skills (Setup D). Run the test configs only after you froze all components.

The search uses one model, but the frozen text goes to both models. Step 5 shows whether the text helps the other model too. A search on DeepSeek can give a different text than a search on Qwen. If the two models need different texts, the team must decide this before the test runs.

## Search for a prompt or a skill

`ai_scientist_eval/optimize_gepa/gepa_prompt.py` uses [GEPA](https://github.com/gepa-ai/gepa) to search for a better text. The script searches one of the following texts:

- **A prompt template (Setup C):** give `--seed` with the start template.
- **The `SKILL.md` text of one skill (Setup D):** give `--skill` with the skill folder. The scripts of the skill, the other skills, and the Setup C prompt stay the same.

The script is adapted from the [harbor-cookbook GEPA recipe](https://github.com/harbor-framework/harbor-cookbook/tree/main/harbor_cookbook/gepa). It runs one Harbor job for each candidate, with the same config as `harbor run`. Thus the agent, the judge, and the concurrency do not change. The setup configs have one agent for each model, so give `--model` with a part of the model name, for example `Qwen3.6` or `DeepSeek`. The search runs each task once for each candidate, not 3 times. The score of a trial is its exam points divided by the maximum points of the task.

Search for a prompt:

```shell
uv run --group optimize --env-file .env python -m ai_scientist_eval.optimize_gepa.gepa_prompt \
  -c configs/setups/B_train.yaml --model Qwen3.6 \
  --seed configs/prompts/exam_v0.md.j2 --max-evals 30
```

Search for the text of one skill:

```shell
uv run --group optimize --env-file .env python -m ai_scientist_eval.optimize_gepa.gepa_prompt \
  -c configs/setups/D_train.yaml --model Qwen3.6 \
  --skill skills/exam-answering --max-evals 30
```

Search the prompt first. Freeze it, and then search the skills.

The search works as follows:

- **Tasks:** use a train config only. Add `--dry-run` to see the train tasks and the validation tasks before a run.
- **Budget:** `--max-evals` counts trials, not candidates. One trial is one task with all its steps. 30 trials take some hours. GEPA checks the budget only between iterations, so a run can use some more trials.
- **Infrastructure failures:** if a trial fails before Harbor grades any step, for example because the agent install fails, the trial runs again in a new job, `<job>-retry<n>`, up to 2 times. If the trial still fails, the search stops. Such a failure must not count as 0 points for the candidate.
- **Reflection model:** the reflection model (default `Qwen3.5-397B-A17B`) uses the agent's endpoint and key. It gets the step scores and the agent's own messages (`--feedback trajectory`). It never gets the verifier output, because the judge text can quote the reference solution.
- **Output:** the script writes to `jobs/gepa/<run name>/`:
  - `best_prompt.md.j2` (prompt search) or `best_SKILL.md` (skill search)
  - `summary.json`, the validation score of each candidate
  - `history.json`, each trial
  - `templates/` or `skills/`, each candidate
  - `jobs/`, the Harbor jobs

The best score comes from 1 sample for each validation task. Before you use the best text, take the following steps:

1. Read the text. It must not contain facts about a question or an answer.
2. Save it as a new file, as described in [Setup C](#setup-c-custom-prompt).
3. Run the train config of the setup, and compare it with the setup before it. See [Train on the dev split](#train-on-the-dev-split).

`ai_scientist_eval/optimize_dspy/` does the same prompt search with `dspy.GEPA`, for a comparison. It uses the same Harbor layer, the same configs, and the same score. It writes to `jobs/gepa-dspy/<run name>/`. It can search a prompt only, not a skill.

```shell
uv run --group optimize-dspy --env-file .env python -m ai_scientist_eval.optimize_dspy \
  -c configs/setups/B_train.yaml --model Qwen3.6 \
  --seed configs/prompts/exam_v0.md.j2 --max-evals 30
```

## Analyze failed trials

`harbor analyze` gives each trial to an AI agent. The analyzer assigns the lost points to one cause: model, skill, harness, infrastructure, or grading/task. The rubric is `configs/analyze/trace_rubric.toml`, and the prompt is `configs/analyze/trace_prompt.txt`.

```shell
set -a; . ./.env; set +a
uv run harbor analyze jobs/<job> --failing \
  -r configs/analyze/trace_rubric.toml \
  -p configs/analyze/trace_prompt.txt \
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

## Other harnesses

The following configs run other harnesses with Qwen3.6-35B-A3B and the earlier judge (`Qwen3.8-27B`). They are not part of setups A to D. Give one harness config and one exam config from `configs/exams/`:

- `configs/harnesses/`: `opencode` (OpenCode v1), `goose`, `copilot-cli`, `openhands-sdk`, `terminus-2`, `vibe`, and `grok-build`
- `configs/pi.yaml` and `configs/qwen-coder.yaml`
- `configs/test_all_agents.yaml`: a job with 7 agents on the test split, for final runs only. The file is a joined copy of other configs. Its header lists the source files.

## Tests

Run the unit tests with the following command:

```shell
uv run python -m unittest discover tests
```

The tests cover the following:

- `tests/test_setups.py`: the setup configs differ only in the component that each setup adds, and the train and test configs differ only in the tasks.
- `tests/test_skill_scripts.py`: `calc.py` and `check_answer.py`.
- `tests/test_targets.py`: a skill candidate of the optimizer replaces the skill of the same name.

## Judge calibration

[`calibration/`](calibration/README.md) compares candidate LLM judges with reference grades. It uses the grading code of the tasks. The setups use `GLM-5.3` as the judge. `calibration/judges.toml` lists it as `glm_5p3`, but `calibration/results/` has no results for it yet.

## Baselines

[`configs/baselines/`](configs/baselines) runs the same setup for each model. The setup has the following settings:

- OpenCode, with temperature 1.0
- Text and image input
- 3 trials for each question
- The judge from the calibration (`common.yaml`)
- One file for each model and output limit (8k or 16k tokens for each model call)
- The same prompt for every model, [`prompt.md.j2`](configs/baselines/prompt.md.j2). The prompt wraps the instruction of each task and tells the agent to open the figures in `/app/images/`.
- Web search and web fetch off, and OpenCode pinned to one version

The main experiments use the `core-dev-dev` subset of the HF dataset `ksych/eth-exam-bench-vis`. Until a dataset release contains this subset, generate the tasks in the `../ai-scientist-dataset-item-choice` worktree, on the `item-choice` branch. Its README describes the steps: `hf_dataset_utils.fetch`, then `task_generator.generate`. `configs/exams/core_dev_dev.yaml` reads the tasks from `../ai-scientist-dataset-item-choice/tasks/dev`.

```shell
set -a; . ./.env; set +a
uv run harbor run -y -c configs/baselines/common.yaml -c configs/baselines/qwen_3p6_35b_out8k.yaml \
  -c configs/exams/core_dev_dev.yaml --job-name qwen_3p6_35b_out8k-core-dev-dev
python baselines/summarize.py     # mean and best-of-3 for each job
```

Do not add a setup config from `configs/setups/` as a third config. Harbor appends the agent lists, so its agent would run too.

[`baselines/results_core_dev_dev.md`](baselines/results_core_dev_dev.md) has the results on core-dev-dev. `baselines/split_difficulty.py` splits core-dev-dev by how well these runs did on each task:

- `configs/exams/core_dev_dev_hard.yaml`: 61 tasks
- `configs/exams/core_dev_dev_rest.yaml`: 107 tasks

Give one of these files in place of `core_dev_dev.yaml`.
