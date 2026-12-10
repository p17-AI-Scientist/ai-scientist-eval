"""What a candidate is: the text that a search changes, its checks, and its rules.

This package imports nothing else from `optimization`. The layers above it
(harbor_io, gepa_search, dspy_search) import from it.

- base: the Target protocol, candidate IDs, and the task context for the rules.
- prompt: a Harbor prompt template (Setup C).
- skill: the SKILL.md text of one skill (Setup D).
"""
