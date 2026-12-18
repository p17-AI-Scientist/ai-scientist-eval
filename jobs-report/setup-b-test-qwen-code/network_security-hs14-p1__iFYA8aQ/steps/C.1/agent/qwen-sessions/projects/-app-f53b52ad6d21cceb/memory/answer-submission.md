---
name: Answer submission convention
description: Format and location for submitting exam answers in this Network Security course project
type: project
category: project_introduction
keywords:
  - "exam answers submission"
  - "Network Security course"
  - "/app/answers directory"
  - "JSON answer format"
  - "Markdown reasoning files"
usage_scenarios:
  - "grading exam submissions"
  - "automating answer parsing"
  - "structuring future coursework"
---

Exam answers are submitted to `/app/answers/` in two file formats:

- **JSON files** (e.g., `A.json`): Structured answers in `{"answers": {"<label>": "<choice>"}}` format for multiple-choice / true-false questions.
- **Markdown files** (e.g., `B.1.md`): Written explanations with rigorous reasoning, using the same term list format with LaTeX/Unicode math allowed.

Each file is named after its question sub-part. Only the specified file is graded per question.
