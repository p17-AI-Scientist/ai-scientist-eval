# Baselines on core-dev (168 questions)

Harbor + opencode 1.19.5, one shared prompt, web tools off, temperature 1.0, 3 trials per question,
judge Qwen3.8-27B. Built 2026-11-08 from jobs/dev-*; rescored 2026-11-25 with the grading guides
(`python baselines/results_tables.py --regrade jobs/regrade-glm-5.3+kimi-k3.1-pro`).

- Scores are % of points; each question counts the same. "mean" averages a question's trials,
  "best-of-k" takes its best of the first k trials (by start time).
- Grading: the 101 LLM-judged questions are scored with grading guides (GLM-5.3, reviewed by
  Kimi-K3.1-Pro, big movers audited by hand) added to the judge's rubric, by regrading the trials
  (`baselines/regrade.py`). Questions checked by code are unchanged. New runs get the same judge
  from `configs/exams/core_dev_guided.yaml`.
- Hard / rest: the difficulty attribute in configs/exams/core_dev_difficulty.yaml (45 / 123
  questions, `baselines/difficulty.py`). A question is hard if its score, averaged over each model's
  runs and then over Qwen and DeepSeek, is below 0.9; 4 borderline questions were decided by hand
  audits instead. Gemma was left out, so its hard/rest gap is a check on the split. Qwen's and
  DeepSeek's own hard scores are biased low, because the split was chosen from their results.
- \* DeepSeek 16k was stopped early (2 trials on 80 questions, 3 on 88). Gemma's trials after
  2026-11-08 01:40 UTC were dropped: the endpoint returned garbage for long prompts (2 trials on
  145 questions, 3 on 23). Best-of-3 is not given for these two.

| model | max output | trials | mean | best-of-2 | best-of-3 | hard mean | rest mean |
|---|---|---:|---:|---:|---:|---:|---:|
| Qwen3.6-35B-A3B | 8k | 504 | 86.8 | 93.1 | 94.1 | 57.0 | 97.7 |
| Qwen3.6-35B-A3B | 16k | 504 | 87.2 | 93.0 | 93.6 | 58.3 | 97.7 |
| DeepSeek V4.1 Flash | 8k | 504 | 90.6 | 94.4 | 95.7 | 69.8 | 98.3 |
| DeepSeek V4.1 Flash | 16k* | 424 | 94.2 | 96.0 | – | 78.9 | 99.8 |
| Gemma-4-31B | 8k* | 359 | 73.8 | 82.7 | – | 53.1 | 81.3 |

Mean % by exam:

| exam | questions | Qwen3.6 8k | Qwen3.6 16k | DeepSeek 8k | DeepSeek 16k* | Gemma 8k* |
|---|---:|---:|---:|---:|---:|---:|
| Applied Cryptography FS20 | 26 | 82.8 | 81.3 | 86.0 | 96.4 | 74.4 |
| Computer Vision HS21 | 35 | 91.1 | 93.6 | 93.9 | 95.5 | 76.2 |
| Digital Design and Computer Architecture FS23 \| 3 | 18 | 82.4 | 81.9 | 84.6 | 91.3 | 64.4 |
| Introduction to Machine Learning FS20 | 52 | 86.5 | 85.3 | 90.4 | 89.4 | 67.3 |
| Numerical Methods for CS(E) FS12 | 18 | 88.6 | 93.4 | 91.7 | 99.3 | 76.8 |
| Wahrscheinlichkeit und Statistik HS20 | 19 | 87.7 | 87.7 | 96.5 | 100.0 | 92.1 |

Mean % by question type:

| question type | questions | Qwen3.6 8k | Qwen3.6 16k | DeepSeek 8k | DeepSeek 16k* | Gemma 8k* |
|---|---:|---:|---:|---:|---:|---:|
| item_choice | 4 | 75.6 | 78.3 | 65.8 | 79.2 | 55.8 |
| multiple_choice | 54 | 83.3 | 80.9 | 91.4 | 90.1 | 70.4 |
| open_ended | 101 | 88.6 | 90.4 | 90.8 | 97.0 | 76.9 |
| true_false | 9 | 92.6 | 92.6 | 96.3 | 94.4 | 66.7 |

## Hard-split size by threshold

Number of hard questions (of 168) for each rule; "rest" is 168 minus this. A question's score in one
run is its mean reward over that run's trials.

- **per model, without Gemma** (the rule of the difficulty table, before hand audits): average each
  model's runs, then average Qwen and DeepSeek. The next two columns give Gemma's mean on the
  resulting hard and rest questions. At 0.9 this gives 45 questions, as the table does: its audits
  swap two questions each way.
- **average** / **min** over runs: hard if the average of the run scores / any run score is below
  the threshold. "5 runs" is all runs; "without 16k" is Qwen 8k, DeepSeek 8k and Gemma 8k. Min is
  driven mostly by Gemma, the weakest run.

| threshold | per model, without Gemma | Gemma on hard % | Gemma on rest % | average, 5 runs | min, 5 runs | average, without 16k | min, without 16k |
|---:|---:|---:|---:|---:|---:|---:|---:|
| < 0.5 | 11 | 22.1 | 77.4 | 11 | 38 | 13 | 36 |
| < 0.6 | 11 | 22.1 | 77.4 | 11 | 66 | 19 | 61 |
| < 0.7 | 14 | 31.0 | 77.7 | 19 | 91 | 36 | 85 |
| < 0.75 | 17 | 37.1 | 77.9 | 25 | 93 | 39 | 86 |
| < 0.8 | 26 | 46.1 | 78.9 | 31 | 96 | 44 | 89 |
| < 0.85 | 37 | 53.6 | 79.5 | 49 | 99 | 66 | 93 |
| < 0.9 | 45 | 53.6 | 81.2 | 62 | 99 | 89 | 93 |
| < 0.95 | 64 | 65.2 | 79.1 | 96 | 106 | 94 | 97 |
| < 1 | 78 | 68.9 | 78.0 | 108 | 108 | 99 | 99 |
