"""Harbor input and output for the prompt and skill searches.

The GEPA search (`optimization.gepa_search`) uses this package. It imports
optimization.candidates (what a candidate is) and nothing from the search.

- config: merge the YAML configs as `harbor run` does, list and split the tasks.
- runner: run one candidate on some tasks as one Harbor job.
- results: read the exam points and the agent messages of a finished trial.
"""
