"""GEPA search for a Setup C prompt with DSPy (dspy.GEPA).

This package does the same search as `ai_scientist_eval.optimize.gepa_prompt`,
but with the DSPy optimizer, for a comparison. Both use the same Harbor layer
(`ai_scientist_eval.harbor_io`): same configs, same jobs, same score.

    uv run --group optimize-dspy --env-file .env python -m ai_scientist_eval.optimize_dspy \\
        -c configs/opencode_v2.yaml -c configs/exams/dev_tasks.yaml \\
        --seed configs/baselines/prompt.md.j2 --max-evals 30

dspy.GEPA can only change the instructions of a dspy.Predict. Thus the
program is one predictor whose instructions are the prompt text (the part of
the template before `{{ instruction }}`). Its forward() runs a Harbor trial
instead of an LLM call.

Files:
- program.py: the signature and the predictor that runs Harbor.
- metric.py: the score and the text feedback for the reflection model.
- reflection.py: the reflection model, on the agent's endpoint, without a cache.
- search.py: dspy.GEPA settings, the run, and the results.
- cli.py: the command-line options and the output files.
"""
