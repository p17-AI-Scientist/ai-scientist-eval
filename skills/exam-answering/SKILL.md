---
name: exam-answering
description: Procedure for one part of a written university exam question - read, plan, solve, self-check, and write the answer file in the exact format. Use it for every exam question part before you write the answer file.
---

# Exam answering

Use this procedure for each question part. The grader gives points for a correct and complete answer in the requested file and format. Points that you lose for format or for a careless mistake are the easiest to keep.

## 1. Read

- Read the full instruction: the problem context, the question, and "How to submit".
- Write down for yourself: what is given, what is asked, the answer file path, and the answer format.
- Count the sub-questions, cases, and items. Each one needs an answer.
- If the question gives figures in `/app/images/`, open each figure before you answer.
- Use your answers to the earlier parts of the same problem if this part builds on them.

## 2. Plan

- Name the method or theorem that applies, and why it applies here.
- Use the terms and the notation of the question and of the course. If the question uses a specific term, use that term in your answer and define it where needed. Do not replace it with a general synonym.
- For a calculation, write the formula before you put in the numbers.

## 3. Solve

- Do each calculation with a tool, not in your head. Use the `calculator` skill or `python3`.
- Keep exact values (fractions, roots) until the last step. Give a decimal value too if it helps.
- For a proof: state the assumptions, show each step, and say which result each step uses.

## 4. Self-check (do not skip)

- Did you answer every sub-question and every item?
- Check the result in a second way: put it back into the equation, check a special case, check the units, check that a probability is in [0, 1], or estimate the order of magnitude.
- For multiple choice and true/false: check each option on its own. Do not decide from one option.
- If the check fails, find the error and solve again.

## 5. Write the answer file

- Write to exactly the path in "How to submit". An answer that is only in your reply gets 0 points.
- Use exactly the format of the instruction:
  - JSON: the same top-level key, the same label style (for example `A` or `1`), and the same choice values as the instruction shows. Write only the JSON object.
  - Markdown: start with the final result in one line, then give the reasoning, as in a written exam.
- Then run the format check:

  ```
  python3 scripts/check_answer.py /app/answers/<part>.<ext> [--labels A,B,C] [--choices true,false]
  ```

  The script is in the `scripts/` folder of this skill. If the relative path does not work, find it with `find / -name check_answer.py -path '*exam-answering*' 2>/dev/null`.
- Fix each problem that the script shows, and run it again until it shows `OK`.
