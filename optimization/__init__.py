"""Search for a better Setup C prompt or Setup D skill on the dev split.

- gepa_search: GEPA optimize_anything. Searches a prompt template or one SKILL.md.
- dspy_search: dspy.GEPA. Searches a prompt template, for a comparison.
- harbor_io: runs each candidate as a Harbor job and reads the scores.
- candidates: what a candidate is (prompt template or SKILL.md), its checks and rules.

Imports go down only: gepa_search, dspy_search -> harbor_io -> candidates.
"""
