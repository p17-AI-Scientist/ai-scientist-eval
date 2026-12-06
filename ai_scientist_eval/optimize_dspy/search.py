"""Run dspy.GEPA on the exam program and collect the candidates."""

from dataclasses import dataclass
from pathlib import Path

import dspy

from ai_scientist_eval.optimize_dspy.metric import exam_metric
from ai_scientist_eval.optimize_dspy.program import ExamTaker


@dataclass(frozen=True)
class SearchSettings:
    max_evals: int  # budget in trials (GEPA metric calls)
    minibatch: int  # train tasks for each reflection step
    threads: int  # trials at the same time; each trial is its own Harbor job
    log_dir: Path


@dataclass(frozen=True)
class SearchResult:
    best_instructions: str
    candidates: list[tuple[str, float]]  # (instructions, validation score)


def examples(tasks: list[str]) -> list[dspy.Example]:
    return [dspy.Example(task=task).with_inputs("task") for task in tasks]


def run_search(
    program: ExamTaker,
    train: list[str],
    val: list[str],
    reflection_lm: dspy.LM,
    settings: SearchSettings,
) -> SearchResult:
    optimizer = dspy.GEPA(
        metric=exam_metric,
        max_metric_calls=settings.max_evals,
        reflection_minibatch_size=settings.minibatch,
        reflection_lm=reflection_lm,
        candidate_selection_strategy="pareto",
        skip_perfect_score=True,
        use_merge=False,  # 1 predictor: nothing to merge
        num_threads=settings.threads,
        failure_score=0.0,
        perfect_score=1.0,
        log_dir=str(settings.log_dir),
        track_stats=True,
        seed=0,
    )
    optimized = optimizer.compile(program, trainset=examples(train), valset=examples(val))
    details = optimized.detailed_results
    candidates = [
        (candidate.attempt.signature.instructions, score)
        for candidate, score in zip(details.candidates, details.val_aggregate_scores)
    ]
    return SearchResult(best_instructions=optimized.instructions, candidates=candidates)
