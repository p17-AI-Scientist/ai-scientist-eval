# AI Scientist Eval

**Keep this repo private!**

Runs agents on the [CS exam dataset](https://github.com/p17-AI-Scientist/ai-scientist-dataset) with [Harbor](https://docs.harborframework.com) and collects the results.

## Getting Started

1. Install the pinned Harbor version:

   ```shell
   uv sync
   ```

2. Check that you have access to the dataset repo (Harbor uses your git credentials):

   ```shell
   git ls-remote https://github.com/p17-AI-Scientist/ai-scientist-dataset
   ```
   
   Enter a GitHub token when asked for a password.

3. Copy the .env file and fill in KEY and JUDGE_API_KEY:

   ```shell
   cp .env.example .env
   ```

4. Make sure Docker is running. If `docker` is not on your PATH (macOS Docker Desktop), add it:

   ```shell
   export PATH="$HOME/.docker/bin:$PATH"
   ```

## Run an exam

```shell
set -a; . ./.env; set +a
uv run harbor run -y -c configs/agent.yaml -c configs/exams/dev_tasks.yaml
```

Results go to `jobs/`. Open them with:

```shell
uv run harbor view jobs
```

## Run the bare-model baseline (Setup A)

`ai_scientist_eval/agents/bare_llm.py` sends the instruction to the model in one call, with no tools. It writes the reply to the answer file that the instruction names (e.g. `/app/answer.md` or `/app/answer.json`). It uses the same model as `configs/agent.yaml`.

```shell
uv sync  # installs the local package so Harbor can import the agent
set -a; . ./.env; set +a
uv run harbor run -y -c configs/bare_llm.yaml -c configs/exams/dev_tasks.yaml
```

Each trial's `agent/` folder holds `instruction.md`, `response.md`, `reasoning.md`, the written answer file, and `llm_call.json`.

## Judge calibration

[`calibration/`](calibration/README.md) compares candidate LLM judges with reference grades. It uses
the tasks' own grading code, so it picks the `JUDGE_MODEL` (and settings) for the runs above.

## Baselines

[`configs/baselines/`](configs/baselines) runs the same setup for each model: opencode, temperature 1.0,
text + image input, 3 trials per question, and the judge chosen in calibration (`common.yaml`). There
is one file per model and output limit (8k or 16k tokens per model call). Every model gets the same
prompt, [`prompt.md.j2`](configs/baselines/prompt.md.j2), which wraps each task's instruction and tells
the agent to open the figures in `/app/images/`. Web search and fetch are off, and opencode is pinned
to one version.

Main experiments use the `core-dev` subset of the HF dataset `ksych/eth-exam-bench-vis` (tag
`core-2026-11-08`: configs `core-dev`, `core-test`, their union `core-all`, and `core-dev-hard` /
`core-dev-rest`; before that tag, `core-dev` / `core-test` were `core-dev-dev` / `core-dev-test`). Until a
dataset release contains it, generate the tasks in the `../ai-scientist-dataset-item-choice` worktree
(branch `item-choice`; see its README: `hf_dataset_utils.fetch`, then `task_generator.generate`);
`configs/exams/core_dev.yaml` reads them from `../ai-scientist-dataset-item-choice/tasks/dev`.

```shell
set -a; . ./.env; set +a
uv run harbor run -y -c configs/baselines/common.yaml -c configs/baselines/qwen_3p6_35b_out8k.yaml \
  -c configs/exams/core_dev.yaml --job-name qwen_3p6_35b_out8k-core-dev
python baselines/summarize.py     # mean and best-of-3 per job
```

Don't layer `configs/agent.yaml` as well: agent lists add up, so its agent would run too.

Results on core-dev are in [`baselines/results_core_dev.md`](baselines/results_core_dev.md).
Each core-dev task has a difficulty attribute in `configs/exams/core_dev_difficulty.yaml`: hard
(45 tasks) if Qwen and DeepSeek scored below 0.9 on it, rest (123) otherwise. Scores of LLM-judged
tasks come from regrading with grading guides, and 4 borderline tasks were decided by hand audits.
Gemma is held out to check it. The table is frozen; `summarize.py` reports hard and rest columns
from it.

New runs should use the guided judge, so that they compare with these scores: build a copy of the
tasks whose judge includes the guides (gitignored), then run on it.

```shell
python baselines/guided_tasks.py      # -> tasks/core-dev-guided; rebuild after editing a guide
uv run harbor run -c configs/baselines/common.yaml -c configs/baselines/<model>.yaml \
  -c configs/exams/core_dev_guided.yaml
# only the hard tasks:
uv run harbor run -c configs/baselines/common.yaml -c configs/baselines/<model>.yaml \
  -p tasks/core-dev-guided $(python baselines/difficulty.py flags hard)
```

Runs made on the original tasks can be regraded with the guides instead (`baselines/regrade.py`).
