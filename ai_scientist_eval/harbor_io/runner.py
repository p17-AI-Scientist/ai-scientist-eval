"""Run one prompt template on some tasks as one Harbor job."""

import asyncio
import json
import logging
import threading
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from harbor.job import Job
from harbor.models.job.config import JobConfig

from ai_scientist_eval.harbor_io.results import Outcome, read_trial
from ai_scientist_eval.harbor_io.templates import candidate_id, check_template

log = logging.getLogger(__name__)


@dataclass(frozen=True)
class RunnerOptions:
    with_messages: bool = True  # put the agent's messages into the side information
    message_chars: int = 2000  # maximum characters of agent messages for each step
    max_prompt_chars: int = 4000  # longer templates get 0 without a run


class HarborRunner:
    """Runs templates with the merged Harbor config. Thread-safe.

    Each call makes one Harbor job in `<out_dir>/jobs/` with 1 sample of each
    task. Harbor limits the concurrency inside the job (n_concurrent_trials).
    Each template and each trial goes to `<out_dir>/history.json`.
    """

    def __init__(self, base_config: dict[str, Any], out_dir: Path, options: RunnerOptions):
        self.base_config = base_config
        self.out_dir = out_dir
        self.options = options
        self.history: list[dict[str, Any]] = []
        self._lock = threading.Lock()
        self._n_jobs = 0

    def __deepcopy__(self, memo: dict) -> "HarborRunner":
        # DSPy copies the program for each candidate. All copies share one runner.
        return self

    def run(self, template: str, tasks: list[str]) -> dict[str, Outcome]:
        cid = candidate_id(template)
        path = self.out_dir / "templates" / f"{cid}.md.j2"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(template)
        if error := check_template(template, path, self.options.max_prompt_chars):
            log.warning("Candidate %s rejected: %s", cid, error)
            outcomes = {t: (0.0, {"task": t, "error": error}) for t in tasks}
            self._record(cid, None, outcomes)
            return outcomes

        with self._lock:
            self._n_jobs += 1
            job_name = f"{self._n_jobs:03d}-{cid}"
        config = json.loads(json.dumps(self.base_config))  # deep copy
        config["job_name"] = job_name
        config["jobs_dir"] = str(self.out_dir / "jobs")
        config["n_samples"] = 1
        agent = config["agents"][0]
        agent["kwargs"] = {**(agent.get("kwargs") or {}), "prompt_template_path": str(path.resolve())}
        config["datasets"][0]["task_names"] = sorted(set(tasks))
        log.info("Job %s: candidate %s on %d tasks", job_name, cid, len(set(tasks)))
        job_dir = asyncio.run(self._run_job(JobConfig.model_validate(config)))

        found: dict[str, Outcome] = {}
        for trial_dir in sorted(job_dir.iterdir()):
            if (trial_dir / "result.json").is_file():
                score, info = read_trial(trial_dir, self.options.with_messages, self.options.message_chars)
                found[info["task"]] = (score, info)
        outcomes = {t: found.get(t, (0.0, {"task": t, "error": "No trial result."})) for t in tasks}
        self._record(cid, job_name, outcomes)
        return outcomes

    @staticmethod
    async def _run_job(config: JobConfig) -> Path:
        job = await Job.create(config)
        await job.run()
        return job.job_dir

    def _record(self, cid: str, job_name: str | None, outcomes: dict[str, Outcome]) -> None:
        """Add the scores to history.json. job is null for a rejected candidate."""
        with self._lock:
            for task, (score, _) in outcomes.items():
                self.history.append({"candidate": cid, "job": job_name, "task": task, "score": score})
            (self.out_dir / "history.json").write_text(json.dumps(self.history, indent=1))
