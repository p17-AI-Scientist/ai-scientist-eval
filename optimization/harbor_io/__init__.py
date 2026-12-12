"""Harbor input and output for the prompt and skill searches.

The GEPA search (`optimization.gepa_search`) uses this package. It imports
nothing from the search: the search gives each candidate kind as a Target
(runner.Target).

- config: merge the YAML configs as `harbor run` does, list and split the tasks.
- runner: run one candidate on some tasks as one Harbor job.
- results: read the exam points and the agent messages of a finished trial.
"""
