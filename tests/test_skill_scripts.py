"""Tests for the scripts in skills/. Run: uv run python -m unittest discover tests"""

import contextlib
import importlib.util
import io
import json
import math
import tempfile
import unittest
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(path: str):
    spec = importlib.util.spec_from_file_location(Path(path).stem, ROOT / path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


calc = load("skills/calculator/scripts/calc.py")
check = load("skills/exam-answering/scripts/check_answer.py")


def run(source: str, exact: bool = False):
    return calc.Evaluator(exact).run(source)


class CalculatorTest(unittest.TestCase):
    def test_exact_mode(self):
        self.assertEqual(run("1/3 + 1/6; 0.1 + 0.2", exact=True), [Fraction(1, 2), Fraction(3, 10)])
        self.assertEqual(run("2**10; 7 // 2", exact=True), [1024, 3])  # integers stay integers
        self.assertIsInstance(run("1/3")[0], float)

    def test_distributions(self):
        self.assertAlmostEqual(run("binom_cdf(20, 20, 0.3)")[0], 1.0)
        self.assertAlmostEqual(run("binom_pmf(2, 4, 0.5)")[0], 6 / 16)
        self.assertAlmostEqual(run("poisson_cdf(50, 3)")[0], 1.0)
        self.assertAlmostEqual(run("normal_cdf(normal_ppf(0.9))")[0], 0.9)
        self.assertAlmostEqual(run("geom_cdf(3, 0.5)")[0], 0.875)
        self.assertAlmostEqual(run("sum(hypergeom_pmf(k, 20, 7, 5) for k in range(6))")[0], 1.0)
        self.assertAlmostEqual(run("expon_cdf(1, 2)")[0], 1 - math.exp(-2))

    def test_number_theory(self):
        self.assertEqual(run("modinv(17, 3120); pow(65, 17, 3233)"), [2753, 2790])
        g, x, y = run("egcd(240, 46)")[0]
        self.assertEqual((g, 240 * x + 46 * y), (2, 2))
        self.assertEqual(run("crt([2, 3, 2], [3, 5, 7])")[0], (23, 105))
        self.assertEqual(run("is_prime(2**61 - 1); is_prime(561); factorize(360); phi(36)"), [True, False, [2, 2, 2, 3, 3, 5], 12])

    def test_bits_and_networks(self):
        self.assertEqual(run("bits(5, 8); popcount(255)"), ["00000101", 8])
        values = run("n = ip_network('10.1.2.3/22'); str(n); n.num_addresses")
        self.assertEqual(values, ["10.1.0.0/22", 1024])

    def test_variables_lambdas_comprehensions(self):
        self.assertEqual(run("a = 3; b = a * 2; [k * b for k in range(3) if k != 1]"), [[0, 12]])
        self.assertEqual(run("sum(map(lambda k: k * k, range(4)))"), [14])
        self.assertEqual(run("k = 9; [k for k in range(2)]; k"), [[0, 1], 9])  # the loop does not change k

    def test_blocked(self):
        for source in ["__import__('os')", "open('x')", "import os", "(1).__class__", "10**10**10", "def f(): pass", "x.y = 1"]:
            with self.subTest(source=source):
                with self.assertRaises((calc.CalcError, SyntaxError)):
                    run(source)

    def test_cli_status(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            self.assertEqual(calc.main(["1 + 1"]), 0)
            self.assertEqual(calc.main(["1 / 0"]), 1)
            self.assertEqual(calc.main(["nope"]), 1)
        self.assertIn("2", out.getvalue())


class CheckAnswerTest(unittest.TestCase):
    def setUp(self):
        self.dir = Path(tempfile.mkdtemp())

    def problems(self, name: str, text: str | None, labels=None, choices=None):
        path = self.dir / name
        if text is not None:
            path.write_text(text)
        return check.check_file(path, labels, choices)

    def test_good_files(self):
        self.assertEqual(self.problems("a.json", json.dumps({"selected": ["B", "D"]}), labels=["A", "B", "C", "D"]), [])
        answers = {"answers": {"1": "true", "2": "false"}}
        self.assertEqual(self.problems("b.json", json.dumps(answers), labels=["1", "2"], choices=["true", "false"]), [])
        self.assertEqual(self.problems("c.md", "The result is 3/4 because ..."), [])

    def test_bad_files(self):
        self.assertIn("does not exist", self.problems("missing.json", None)[0])
        self.assertIn("empty", self.problems("e.md", "  \n")[0])
        self.assertIn("does not parse", self.problems("p.json", "{selected: [B]}")[0])
        self.assertIn("none of", self.problems("k.json", json.dumps({"answer": "B"}))[0])
        self.assertIn("not in the question labels", self.problems("l.json", json.dumps({"selected": ["E"]}), labels=["A", "B"])[0])
        found = self.problems("m.json", json.dumps({"answers": {"Confidentiality": "true"}}), labels=["1", "2"])
        self.assertEqual(len(found), 2)  # an unknown key and missing labels
        self.assertIn("allowed choices", self.problems("v.json", json.dumps({"answers": {"1": "yes"}}), choices=["true", "false"])[0])
        self.assertIn("'$$'", self.problems("f.md", "Result: $$x^2 is the answer")[0])


if __name__ == "__main__":
    unittest.main()
