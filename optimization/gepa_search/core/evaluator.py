"""The GEPA batch evaluator: it runs the candidates as Harbor jobs."""

from collections import defaultdict
from typing import Protocol

from optimization.harbor_io.results import Outcome


class Runner(Protocol):
    def run(self, text: str, tasks: list[str]) -> dict[str, Outcome]: ...


class HarborEvaluator:
    """Evaluates (candidate, task) pairs with one runner call for each candidate.

    One runner call is one Harbor job, so all tasks of a candidate share one
    job, and Harbor limits the concurrency inside it.
    """

    def __init__(self, runner: Runner):
        self.runner = runner

    def __call__(self, pairs: list[tuple[str, str]]) -> list[Outcome]:
        """Return one outcome for each pair, in the order of `pairs`.

        Calls runner.run once for each distinct candidate, with the tasks of
        that candidate in the order of `pairs`. Exceptions of runner.run (for
        example InfraError) propagate.
        """
        tasks_by_candidate: dict[str, list[str]] = defaultdict(list)
        for candidate, task in pairs:
            tasks_by_candidate[candidate].append(task)
        outcomes: dict[tuple[str, str], Outcome] = {}
        for candidate, tasks in tasks_by_candidate.items():
            for task, outcome in self.runner.run(candidate, tasks).items():
                outcomes[(candidate, task)] = outcome
        return [outcomes[pair] for pair in pairs]
