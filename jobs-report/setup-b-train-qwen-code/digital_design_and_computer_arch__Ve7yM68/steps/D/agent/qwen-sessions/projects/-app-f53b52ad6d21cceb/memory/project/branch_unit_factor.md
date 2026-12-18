---
name: Faster branch execution unit factor
description: Improving the branch execution unit reduces branch instruction latency by a factor of 4.
type: project
category: important_decision
keywords:
  - "branch latency reduction factor 4"
  - "faster branch unit"
  - "branch execution improvement"
usage_scenarios:
  - "evaluate design trade‑off for branch acceleration"
  - "re‑calculate CPI with reduced branch latency"
---
A faster branch execution unit reduces the latency of branch instructions from 4 cycles to 1 cycle (factor of 4 reduction).

**Why:** Specified in the exam as an optional hardware enhancement.

**How to apply:** When assessing a design that includes this unit, replace the branch latency in CPI calculations with 1 cycle.
