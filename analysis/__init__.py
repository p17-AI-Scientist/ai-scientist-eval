"""Analyze finished Harbor jobs.

- report.py: total score, its std, and best-of-k for each job, agent, and model.
- trace_rubric.toml, trace_prompt.txt: inputs to `harbor analyze`, which finds
  the cause of the lost points in each failed trial.
- results/: committed result tables.
"""
