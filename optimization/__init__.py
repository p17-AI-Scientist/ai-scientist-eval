"""Search for a better Setup C prompt or Setup D skill on the dev split.

- gepa_search: GEPA optimize_anything. Searches a prompt template or one SKILL.md.
- harbor_io: runs each candidate as a Harbor job and reads the scores.

Imports go down only: gepa_search -> harbor_io -> scoring (the top-level
package with the score rule).
"""
