"""GEPA search (gepa.optimize_anything) for a Setup C prompt or a Setup D skill.

Commands (add --help for the options):

    uv run --group optimize --env-file .env python -m optimization.gepa_search.prompt ...
    uv run --group optimize --env-file .env python -m optimization.gepa_search.skill ...
    uv run --group optimize python -m optimization.gepa_search.status <run name>   # progress table

Modules:
- prompt.py, skill.py: one file for each candidate kind: the command, the
  Target (where the candidate goes in the agent config, and its check), and
  the text that tells the reflection model the rules of the candidate.
- status.py: the progress table of a run, read from its output folder.
- core/: the internal code that both commands share (search flow, evaluator,
  command-line options).

Both commands use optimization.harbor_io to run the candidates as Harbor jobs.
"""
