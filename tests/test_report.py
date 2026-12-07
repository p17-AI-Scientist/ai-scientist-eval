"""Tests for the max@k estimator in analysis/report.py. Run: uv run python -m unittest discover tests"""

import itertools
import math
import random
import statistics
import tempfile
import unittest
from pathlib import Path

from analysis.report import Tasks, TaskStats, total, unbiased_max_at_k


def brute_force(scores: list[float], k: int) -> float:
    """Mean of the best score over every k-subset of the trials."""
    return statistics.fmean(max(subset) for subset in itertools.combinations(scores, k))


class UnbiasedMaxAtKTest(unittest.TestCase):
    def test_k1_is_the_mean(self):
        self.assertAlmostEqual(unbiased_max_at_k([1.0, 4.0, 2.5], 1), 2.5)

    def test_k_equal_n_is_the_max(self):
        self.assertAlmostEqual(unbiased_max_at_k([1.0, 4.0, 2.5], 3), 4.0)

    def test_small_example(self):
        # subsets {0,1} {0,2} {1,2} -> best 1, 2, 2
        self.assertAlmostEqual(unbiased_max_at_k([0.0, 1.0, 2.0], 2), 5 / 3)

    def test_order_does_not_matter(self):
        self.assertAlmostEqual(unbiased_max_at_k([3.0, 0.0, 1.0, 2.0], 2), unbiased_max_at_k([0.0, 1.0, 2.0, 3.0], 2))

    def test_ties(self):
        self.assertAlmostEqual(unbiased_max_at_k([2.0, 2.0, 2.0], 2), 2.0)

    def test_binary_scores_give_pass_at_k(self):
        n, c, k = 5, 2, 3  # 2 correct of 5
        scores = [1.0] * c + [0.0] * (n - c)
        self.assertAlmostEqual(unbiased_max_at_k(scores, k), 1 - math.comb(n - c, k) / math.comb(n, k))

    def test_matches_brute_force(self):
        rng = random.Random(0)
        for _ in range(50):
            scores = [rng.choice([0.0, 0.5, 1.0, rng.random() * 3]) for _ in range(rng.randint(1, 7))]
            for k in range(1, len(scores) + 1):
                self.assertAlmostEqual(unbiased_max_at_k(scores, k), brute_force(scores, k))

    def test_does_not_change_the_input(self):
        scores = [3.0, 1.0, 2.0]
        unbiased_max_at_k(scores, 2)
        self.assertEqual(scores, [3.0, 1.0, 2.0])

    def test_k_out_of_range(self):
        for k in (0, -1, 4):
            with self.assertRaises(ValueError):
                unbiased_max_at_k([1.0, 2.0, 3.0], k)


def stats(*task_points: list[float]) -> dict[str, TaskStats]:
    return {
        f"task-{i}": TaskStats(points=points, mean=statistics.fmean(points), var=0.0, tokens_in=0.0,
                               tokens_out=0.0, trials=len(points), incomplete=0)
        for i, points in enumerate(task_points)
    }  # fmt: skip


class TotalMaxAtKTest(unittest.TestCase):
    def test_k_is_the_number_of_trials(self):
        r = total(stats([0.0, 1.0, 2.0], [1.0, 1.0, 1.0]), Tasks())
        self.assertEqual(r["k"], 3)
        self.assertAlmostEqual(r["max_at_k"], 2.0 + 1.0)

    def test_k_is_the_fewest_trials_of_a_task(self):
        # max@3 needs 3 trials of every task, so a task with 2 trials makes k = 2
        r = total(stats([0.0, 1.0, 2.0], [1.0, 2.0]), Tasks())
        self.assertEqual(r["k"], 2)
        self.assertAlmostEqual(r["max_at_k"], 5 / 3 + 2.0)

    def test_one_trial_gives_the_mean(self):
        r = total(stats([4.0], [1.0, 3.0]), Tasks())
        self.assertEqual(r["k"], 1)
        self.assertAlmostEqual(r["max_at_k"], r["points"])

if __name__ == "__main__":
    unittest.main()
