---
name: exam project structure and format
description: Network Security lab exam uses written answers in /app/answers/X.md Markdown files with rigorous reasoning, graded only by file content
type: project
category: testing_standard
keywords:
  - "Network Security exam"
  - "lab exam format"
  - "Markdown answers"
  - "academic exam"
usage_scenarios:
  - Writing answers for follow-up exam questions
  - Understanding grading expectations and format
  - Structuring technical explanations in exam style
---

The project is a Network Security lab exam consisting of written questions answered in Markdown format at `/app/answers/X.md`.

**Format rules:**
- Each question (A, B, etc.) is answered in a separate file under `/app/answers/`.
- Answers must include rigorous reasoning for each claim, as in a written exam.
- Only the content of the answer file is graded.
- LaTeX or Unicode math notation is acceptable.
- Total points: 8, distributed across questions (e.g., Question A: iptables — 2 points; Question B: nmap — 2 points).

**Lab topics covered:**
- Linux firewall configuration with iptables (FORWARD chain, DROP target)
- Host and port scanning with nmap (open, filtered, unfiltered states)
- IPSec connection setup
- Web application security
