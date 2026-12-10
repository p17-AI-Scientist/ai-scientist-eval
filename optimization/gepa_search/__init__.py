"""GEPA search (gepa.optimize_anything) for a Setup C prompt or a Setup D skill.

Commands (add --help for the options):

    uv run --group optimize --env-file .env python -m optimization.gepa_search.prompt ...
    uv run --group optimize --env-file .env python -m optimization.gepa_search.skill ...

Modules:
- prompt.py, skill.py: the command of each search, and the text that tells the
  reflection model what the candidate is and which rules it must keep.
- core/: the internal code that both commands share (search flow, evaluator,
  command-line options).

optimization.dspy_search does the same prompt search with dspy.GEPA. Both use
optimization.harbor_io to run the candidates as Harbor jobs.
"""
