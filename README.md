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
`baselines/split_difficulty.py --exclude gemma` splits core-dev by how well Qwen and DeepSeek did
on each task (below 0.9 is hard): `configs/exams/core_dev_hard.yaml` (47 tasks) and
`core_dev_rest.yaml` (121). Gemma is held out to check the split. Pass either file instead of
`core_dev.yaml`.

## Review failed trials

`baselines/review_server.py` is a local page for going over trials that lost points:

```shell
uv run python baselines/review_server.py   # then open http://127.0.0.1:8767
```

It reads every job in `jobs/` and shows, per trial, the question with its figures, the reference
solution, the answer file, the judge's scores and reasoning per sample, the agent's trajectory, and
the same question's trials in other jobs. Filters: jobs, hard/rest split, exam, question type,
outcome (no answer, scored 0, partial). It runs only on this machine (127.0.0.1).

Label why a trial lost points (calculation, concept, misread, incomplete, format, figure, budget,
judge, reference; keys 1-9, `s` to save). Labels go to `baselines/failure_labels.jsonl`, which is
git-ignored because notes may quote exam text; the label counts show which tools or judge fixes
would help most.
