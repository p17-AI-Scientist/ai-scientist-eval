"""GEPA search (gepa.optimize_anything) for a Setup C prompt or a Setup D skill.

    uv run --group optimize --env-file .env python -m optimization.gepa_search --help

Files:
- cli.py: the command-line options, the search objective, and the output files.

optimization.dspy_search does the same prompt search with dspy.GEPA. Both use
optimization.harbor_io to run the candidates as Harbor jobs.
"""
