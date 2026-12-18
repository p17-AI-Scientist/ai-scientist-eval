---
name: Application A instruction mix
description: Fraction of each instruction type in application A as defined in the exam.
type: project
category: project_introduction
keywords:
  - "application A load fraction"
  - "application A store fraction"
  - "application A arithmetic fraction"
  - "application A branch fraction"
  - "instruction mix A"
usage_scenarios:
  - "weight CPI calculation"
  - "performance analysis of program A"
---
Instruction mix for application A:
- Load instructions: 20% (0.20)
- Store instructions: 20% (0.20)
- Arithmetic instructions: 50% (0.50)
- Branch instructions: 10% (0.10)

**Why:** The exam provides these percentages to define the workload for performance evaluation.

**How to apply:** Multiply each instruction type's latency by its fraction to compute the overall CPI for program A.
