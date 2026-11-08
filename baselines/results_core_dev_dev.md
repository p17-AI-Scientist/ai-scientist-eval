# Baselines on core-dev-dev (168 questions)

Harbor + opencode 1.19.5, one shared prompt, web tools off, temperature 1.0, 3 trials per question,
judge Qwen3.8-27B. Built 2026-11-08 from jobs/dev-*.

- Scores are % of points; each question counts the same. "mean" averages a question's trials,
  "best-of-k" takes its best of the first k trials (by start time).
- Hard / rest: configs/exams/core_dev_dev_{hard,rest}.yaml (47 / 121 questions), built by
  `python baselines/split_difficulty.py --exclude gemma`. A question is hard if its score, averaged
  over each model's runs and then over Qwen and DeepSeek, is below 0.9. Gemma was left out, so its
  hard/rest gap is a check on the split. Qwen's and DeepSeek's own hard scores are biased low,
  because the split was chosen from their results.
- \* DeepSeek 16k was stopped early (2 trials on 80 questions, 3 on 88). Gemma's trials after
  2026-11-08 01:40 UTC were dropped: the endpoint returned garbage for long prompts (2 trials on
  145 questions, 3 on 23). Best-of-3 is not given for these two.

| model | max output | trials | mean | best-of-2 | best-of-3 | hard mean | rest mean |
|---|---|---:|---:|---:|---:|---:|---:|
| Qwen3.6-35B-A3B | 8k | 504 | 85.7 | 91.9 | 93.5 | 53.1 | 98.3 |
| Qwen3.6-35B-A3B | 16k | 504 | 86.1 | 93.0 | 93.5 | 56.0 | 97.8 |
| DeepSeek V4.1 Flash | 8k | 504 | 90.4 | 94.6 | 95.9 | 68.5 | 98.9 |
| DeepSeek V4.1 Flash | 16k* | 424 | 93.7 | 95.7 | – | 77.8 | 99.8 |
| Gemma-4-31B | 8k* | 359 | 73.3 | 82.1 | – | 53.7 | 80.8 |

Mean % by exam:

| exam | questions | Qwen3.6 8k | Qwen3.6 16k | DeepSeek 8k | DeepSeek 16k* | Gemma 8k* |
|---|---:|---:|---:|---:|---:|---:|
| Applied Cryptography FS20 | 26 | 84.2 | 82.9 | 86.7 | 96.9 | 78.1 |
| Computer Vision HS21 | 35 | 91.2 | 93.8 | 93.8 | 95.0 | 75.6 |
| Digital Design and Computer Architecture FS23 \| 3 | 18 | 72.9 | 73.9 | 82.7 | 90.9 | 60.8 |
| Introduction to Machine Learning FS20 | 52 | 86.5 | 85.3 | 90.4 | 89.4 | 67.3 |
| Numerical Methods for CS(E) FS12 | 18 | 85.2 | 88.8 | 90.2 | 94.7 | 71.5 |
| Wahrscheinlichkeit und Statistik HS20 | 19 | 87.7 | 87.5 | 96.5 | 100.0 | 92.1 |

Mean % by question type:

| question type | questions | Qwen3.6 8k | Qwen3.6 16k | DeepSeek 8k | DeepSeek 16k* | Gemma 8k* |
|---|---:|---:|---:|---:|---:|---:|
| item_choice | 4 | 75.6 | 78.3 | 65.8 | 79.2 | 55.8 |
| multiple_choice | 54 | 83.3 | 80.9 | 91.4 | 90.1 | 70.4 |
| open_ended | 101 | 86.7 | 88.6 | 90.3 | 96.1 | 76.1 |
| true_false | 9 | 92.6 | 92.6 | 96.3 | 94.4 | 66.7 |

## Hard-split size by threshold

Number of hard questions (of 168) for each rule; "rest" is 168 minus this. A question's score in one
run is its mean reward over that run's trials.

- **per model, without Gemma** (the committed rule): average each model's runs, then average Qwen
  and DeepSeek. The last two columns give Gemma's mean on the resulting hard and rest questions.
- **average** / **min** over runs: hard if the average of the run scores / any run score is below
  the threshold. "5 runs" is all runs; "without 16k" is Qwen 8k, DeepSeek 8k and Gemma 8k. Min is
  driven mostly by Gemma, the weakest run.

| threshold | per model, without Gemma | Gemma on hard % | Gemma on rest % | average, 5 runs | min, 5 runs | average, without 16k | min, without 16k |
|---:|---:|---:|---:|---:|---:|---:|---:|
| < 0.5 | 13 | 27.2 | 77.1 | 14 | 44 | 17 | 42 |
| < 0.6 | 14 | 26.3 | 77.5 | 15 | 70 | 22 | 64 |
| < 0.7 | 19 | 34.1 | 78.3 | 23 | 93 | 38 | 86 |
| < 0.75 | 23 | 39.5 | 78.6 | 27 | 94 | 41 | 86 |
| < 0.8 | 32 | 45.6 | 79.8 | 32 | 94 | 47 | 87 |
| < 0.85 | 37 | 50.2 | 79.8 | 50 | 99 | 67 | 91 |
| < 0.9 | 47 | 53.7 | 80.8 | 61 | 99 | 88 | 91 |
| < 0.95 | 63 | 63.2 | 79.3 | 96 | 104 | 92 | 94 |
| < 1.0 | 73 | 65.4 | 79.3 | 106 | 106 | 98 | 98 |
