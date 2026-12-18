---
name: P2 processor changes
description: Changes introduced in processor P2 relative to P1: doubled clock frequency and increased instruction latencies.
type: project
category: important_decision
keywords:
  - "P2 clock frequency doubled"
  - "P2 load latency increase"
  - "P2 store latency increase"
  - "P2 arithmetic latency increase"
  - "P2 branch latency increase"
usage_scenarios:
  - "compare CPI between P1 and P2"
  - "evaluate performance impact of frequency scaling"
---
Processor P2 modifications:
- Clock frequency is twice that of P1.
- Load latency increases by 2 cycles (from 10 to 12).
- Store latency increases by 2 cycles (from 8 to 10).
- Arithmetic latency increases by 2 cycles (from 4 to 6).
- Branch latency increases by 1 cycle (from 4 to 5).

**Why:** Defined in the exam problem to assess the effect of frequency scaling and latency changes.

**How to apply:** Use these new latencies when computing CPI for P2, and account for the doubled frequency when converting CPI to execution time.
