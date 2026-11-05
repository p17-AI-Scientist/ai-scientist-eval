# Judge calibration

Picks the LLM judge for the open-ended questions: each candidate judge grades the same answers, and
its points are compared with reference grades.

Every judge is run through `grade.py`, a verbatim copy of the tasks' `tests/grade.py`
(ai-scientist-dataset `v0.1.0`, sha256 `f3964783…`). It has the same prompt, JSON parsing and retries,
and takes the median of `JUDGE_SAMPLES` samples. So a judge scores here exactly as it would in a Harbor
run with the same `JUDGE_*` settings. If the dataset's `grade.py` changes, copy it again: every judge is
then graded again, because the hash of `grade.py` is part of each judge's settings.

## Data

- `items.jsonl`: 70 open-ended questions, one per row, in the shape a Harbor task grades:
  - `question`: the `question.json` fields used by `grade.py`;
  - `response`: the answer to that question only;
  - `source`: where it came from.
- `human_grades.jsonl`: reference points per question:
  - `claude`: all 70;
  - `me`: 5 so far.

  New grades are added as new lines; the latest line per question and grader wins.
- `samples/review_me.txt`: the 28 questions picked for manual review (the 7 answers chosen earlier).

The items come from the eth-exam-bench calibration sample (`sample_v2`, 36 solver answers to whole
problems). `build_items.py` split them into questions:

- **Checkbox questions are left out.** Harbor grades true/false and multiple choice by answer key,
  never by the judge, so 50 of the 122 graded parts drop out.
- **Questions with no answer are left out.** Two answers were cut off before reaching a question.
  Harbor scores an empty answer 0 without asking the judge.
- **One answer is kept whole.** gpt-oss-120b on Compiler Design HS23 P11 fills its 11 gaps in one
  table, so the judge sees the whole answer (marked "whole answer" in the review page).
- **Splits checked against the real tasks.** The two questions that exist as published tasks
  (`advanced_algorithms-hs24-p1-qa`, `-p3-qb`) come out identical to their `question.json`.

The solver answers were written for the whole problem at once, not one question at a time as a
Harbor agent writes them. Some answers therefore refer to earlier parts ("as shown in A").

To rebuild (needs `../eth-exam-bench`): `python calibration/build_items.py` (`--check` prints every
split). Rebuilding overwrites `human_grades.jsonl` with the grades from eth-exam-bench, so grades made
here would be lost; don't rebuild after grading here.

## Run

```shell
set -a; . ./.env; set +a          # JUDGE_API_KEY
python calibration/run_judges.py qwen_3p8_27b_nothink qwen_3p5_397b_nothink gpt_oss_120b
python calibration/agreement.py   # table: judge vs reference
python calibration/review_server.py   # http://127.0.0.1:8766
```

- **`run_judges.py`** takes judge names from `judges.toml`, or `--all`.
  - `--only calibration/samples/review_me.txt` limits it to a subset.
  - `--dry-run` prints one judge prompt without calling anything.
  - Results go to `results/<judge>.jsonl`. A rerun skips questions already graded and retries failed ones.
  - A full run is 70 × 3 = 210 calls per judge. The endpoint allows about 15 requests per minute per
    model, so keep `--workers` at 2.
- **`agreement.py`** compares each judge with the reference: `me` where graded, `claude` elsewhere
  (`--ref claude|me|consensus`).
  - The main column, answer MAE, counts each solver answer once. HS23 P11's eleven 0.5-point gaps
    count as one answer, not eleven.
  - It also shows bias (positive = more lenient), self-consistency across samples, failures and
    time per question.
  - The first row compares the two manual graders, as a noise floor.
- **`review_server.py`** opens on `review_me` in blind mode, grading as `me`: type the points and
  press `s`. Untick "blind" to compare with Claude and the judges afterwards.

## Things to watch

- **Long reasoning can fail.** `grade.py` gives each HTTP call 120 s. Judges that reason (gpt-oss,
  GLM-5.3, DeepSeek with thinking) can run past that on long answers; they then fail here, as they
  would in Harbor. The `failed` column shows it.
- **Copy the judge's settings into Harbor.** For a judge with `thinking = true` or a larger
  `max_tokens`, set the same `JUDGE_THINKING` / `JUDGE_MAX_TOKENS` in the Harbor run; the task.toml
  defaults are `false` / `2048`.
- **Old results don't carry over.** Results from eth-exam-bench (different prompt, whole problems
  graded at once) aren't reused.
