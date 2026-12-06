"""Harbor input and output for the prompt search scripts.

Both optimizers use this package: `ai_scientist_eval.optimize` (GEPA
optimize_anything) and `ai_scientist_eval.optimize_dspy` (dspy.GEPA).

- config: merge the YAML configs as `harbor run` does, list and split the tasks.
- templates: check and build Harbor prompt templates; the shared prompt rules.
- runner: run one template on some tasks as one Harbor job.
- results: read the exam points and the agent messages of a finished trial.
"""
