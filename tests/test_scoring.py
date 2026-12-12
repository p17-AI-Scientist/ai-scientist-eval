"""Tests for the score rule in scoring/. Run: uv run python -m unittest tests.test_scoring"""

import unittest

from scoring import step_exam_points, step_max_points


class StepMaxPointsTest(unittest.TestCase):
    def test_metadata_steps_in_task_toml_order(self):
        toml = {"metadata": {"max_points": 7.0, "steps": [{"name": "B", "max_points": 3}, {"name": "A", "max_points": 4.5}]}}
        self.assertEqual(list(step_max_points(toml).items()), [("B", 3.0), ("A", 4.5)])

    def test_step_without_max_points(self):
        toml = {"metadata": {"steps": [{"name": "A", "max_points": 4.0}, {"name": "B"}]}}
        self.assertEqual(step_max_points(toml), {"A": 4.0, "B": None})

    def test_no_metadata_steps_is_one_step(self):
        self.assertEqual(step_max_points({"metadata": {"max_points": 6}}), {"": 6.0})
        self.assertEqual(step_max_points({}), {"": None})


def step(points=None, graded=True) -> dict:
    rewards = {"reward": 0.6667} if points is None else {"reward": 0.6667, "points": points}
    return {"step_name": "A", "verifier_result": {"rewards": rewards} if graded else None}


class StepExamPointsTest(unittest.TestCase):
    def test_verifier_points_over_number_of_steps(self):
        # The verifier writes exam points x 6 steps: 4 exam points.
        self.assertEqual(step_exam_points(step(24.0), 6), 4.0)

    def test_reward_is_not_used(self):
        # reward 0.6667 is rounded; 16/3 / 2 = 8/3 exactly.
        self.assertAlmostEqual(step_exam_points(step(16.0 / 3), 2), 8 / 3, places=12)

    def test_one_step(self):
        self.assertEqual(step_exam_points(step(5.0), 1), 5.0)

    def test_no_result_is_none(self):
        self.assertIsNone(step_exam_points(step(graded=False), 3))
        self.assertIsNone(step_exam_points(step(points=None), 3))
        self.assertIsNone(step_exam_points({}, 3))

    def test_zero_points_is_zero(self):
        self.assertEqual(step_exam_points(step(0.0), 3), 0.0)

    def test_whole_result_json_of_a_trial_without_steps(self):
        result = {"verifier_result": {"rewards": {"points": 7.0}}}
        self.assertEqual(step_exam_points(result, 1), 7.0)


if __name__ == "__main__":
    unittest.main()
