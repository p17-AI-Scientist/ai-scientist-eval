"""Harbor input and output for the prompt and skill searches.

Both optimizers use this package: `optimization.gepa_search` (GEPA
optimize_anything) and `optimization.dspy_search` (dspy.GEPA).

It imports optimization.candidates (what a candidate is) and nothing from the
optimizers.

- config: merge the YAML configs as `harbor run` does, list and split the tasks.
- runner: run one candidate on some tasks as one Harbor job.
- results: read the exam points and the agent messages of a finished trial.
"""
