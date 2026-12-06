"""Harbor input and output for the prompt search scripts.

Both optimizers use this package: `optimization.gepa_search` (GEPA
optimize_anything) and `optimization.dspy_search` (dspy.GEPA).

- config: merge the YAML configs as `harbor run` does, list and split the tasks.
- templates: check and build Harbor prompt templates; the shared prompt rules.
- runner: run one template on some tasks as one Harbor job.
- results: read the exam points and the agent messages of a finished trial.
"""
