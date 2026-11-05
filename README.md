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

## Judge calibration

[`calibration/`](calibration/README.md) compares candidate LLM judges with reference grades. It uses
the tasks' own grading code, so it picks the `JUDGE_MODEL` (and settings) for the runs above.
