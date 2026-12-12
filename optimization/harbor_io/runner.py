"""Run one candidate (a prompt template or a SKILL.md text) on some tasks as one Harbor job."""

import asyncio
import hashlib
import json
import logging
import threading
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Protocol

from harbor.job import Job
from harbor.models.job.config import JobConfig

from optimization.harbor_io.results import Outcome, infra_failure, read_trial

log = logging.getLogger(__name__)


@dataclass(frozen=True)
class RunnerOptions:
    with_messages: bool = True  # put the agent's messages into the side information
    message_chars: int = 2000  # maximum characters of agent messages for each step
    infra_retries: int = 2  # new jobs for trials with a step that the verifier did not grade


class Target(Protocol):
    """Where a candidate text goes in the agent config.

    The runner writes each candidate to a file, checks it, and puts the file
    into the agent config of the job.
    """

    kind: str  # name of the candidate kind; written to settings.json "target"

    def write(self, out_dir: Path, cid: str, text: str) -> Path:
        """Write the candidate under out_dir. Return the path to give to apply()."""
        ...

    def check(self, text: str, path: Path) -> str | None:
        """Return an error text if the candidate is not valid, else None."""
        ...

    def apply(self, agent: dict[str, Any], path: Path) -> None:
        """Change the agent config in place, so that the agent uses the candidate."""
        ...


def candidate_id(text: str) -> str:
    """A short ID of the text, for file and job names. The same text gets the same ID."""
    return hashlib.sha256(text.encode()).hexdigest()[:10]


class InfraError(RuntimeError):
    """A trial failed for infrastructure reasons after all retries. Stop the search."""


class HarborRunner:
    """Runs candidates with the merged Harbor config. Thread-safe.

    Each call makes one Harbor job in `<out_dir>/jobs/` with 1 sample of each
    task. Harbor limits the concurrency inside the job (n_concurrent_trials).
    The score of each trial goes to `<out_dir>/history.json`.

    A trial with a step that the verifier did not grade (for example, the
    agent install fails, or Docker dies at step 2; see infra_failure) runs
    again in a new job, `<job>-retry<n>`. If it still fails, run() raises
    InfraError.

    If out_dir already holds jobs and history.json (a resumed search), the
    runner keeps the history and numbers its jobs after the existing ones.
    """

    def __init__(
        self,
        base_config: dict[str, Any],
        out_dir: Path,
        options: RunnerOptions,
        target: Target,
    ):
        self.base_config = base_config
        self.target = target
        self.out_dir = out_dir
        self.options = options
        history_path = out_dir / "history.json"
        self.history: list[dict[str, Any]] = json.loads(history_path.read_text()) if history_path.is_file() else []
        self._lock = threading.Lock()
        # Job names start with a 3-digit counter. Continue after the jobs of an
        # earlier part of the run: Harbor resumes a job folder of the same name.
        jobs_dir = out_dir / "jobs"
        self._n_jobs = max((int(d.name[:3]) for d in jobs_dir.iterdir() if d.name[:3].isdigit()), default=0) if jobs_dir.is_dir() else 0

    def run(self, template: str, tasks: list[str]) -> dict[str, Outcome]:
        """Run the candidate text (a prompt template or a SKILL.md) on the tasks.

        Returns one outcome for each task. A candidate that fails the target's
        check gets 0 on each task, and no job runs. Raises InfraError (see the
        class docstring).
        """
        cid = candidate_id(template)
        path = self.target.write(self.out_dir, cid, template)
        if error := self.target.check(template, path):
            log.warning("Candidate %s rejected: %s", cid, error)
            outcomes = {t: (0.0, {"task": t, "error": error}) for t in tasks}
            self._record(cid, None, outcomes)
            return outcomes

        with self._lock:
            self._n_jobs += 1
            job_name = f"{self._n_jobs:03d}-{cid}"
        trial_dirs: dict[str, Path] = {}
        pending = sorted(set(tasks))
        for attempt in range(self.options.infra_retries + 1):
            name = job_name if attempt == 0 else f"{job_name}-retry{attempt}"
            log.info("Job %s: candidate %s on %d tasks", name, cid, len(pending))
            trial_dirs.update(asyncio.run(self._run_job(self._job_config(name, path, pending))))
            failed = {t: infra_failure(trial_dirs[t]) if t in trial_dirs else "NoTrialResult" for t in pending}
            pending = sorted(t for t, error in failed.items() if error)
            if not pending:
                break
            log.warning("Job %s: infrastructure failure on %s", name, {t: failed[t] for t in pending})
        if pending:
            raise InfraError(
                f"Candidate {cid}: {len(pending)} trials failed for infrastructure reasons "
                f"after {self.options.infra_retries} retries: {pending}. See {self.out_dir / 'jobs'}."
            )

        outcomes: dict[str, Outcome] = {}
        for task in tasks:
            outcomes[task] = read_trial(trial_dirs[task], self.options.with_messages, self.options.message_chars)
        self._record(cid, job_name, outcomes)
        return outcomes

    def _job_config(self, job_name: str, candidate_path: Path, tasks: list[str]) -> JobConfig:
        config = json.loads(json.dumps(self.base_config))  # deep copy
        config["job_name"] = job_name
        config["jobs_dir"] = str(self.out_dir / "jobs")
        config["n_samples"] = 1
        config["quiet"] = True  # live progress bars would fill the GEPA run log
        agent = config["agents"][0]
        self.target.apply(agent, candidate_path)
        config["datasets"][0]["task_names"] = tasks
        return JobConfig.model_validate(config)

    @staticmethod
    async def _run_job(config: JobConfig) -> dict[str, Path]:
        """Run the job. Return the trial folder of each task (the last one if more)."""
        job = await Job.create(config)
        await job.run()
        trial_dirs: dict[str, Path] = {}
        for trial_dir in sorted(job.job_dir.iterdir()):
            result_path = trial_dir / "result.json"
            if result_path.is_file():
                task_path = json.loads(result_path.read_text())["config"]["task"]["path"]
                trial_dirs[Path(task_path).name] = trial_dir
        return trial_dirs

    def _record(self, cid: str, job_name: str | None, outcomes: dict[str, Outcome]) -> None:
        """Add the scores to history.json. job is null for a rejected candidate."""
        with self._lock:
            for task, (score, _) in outcomes.items():
                self.history.append({"candidate": cid, "job": job_name, "task": task, "score": score})
            (self.out_dir / "history.json").write_text(json.dumps(self.history, indent=1))
