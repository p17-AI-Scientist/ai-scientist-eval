---
name: Faster memory device factor
description: Adding a faster memory device halves the latency of load and store instructions.
type: project
category: important_decision
keywords:
  - "memory latency reduction factor 2"
  - "faster memory device"
  - "load/store latency halve"
usage_scenarios:
  - "evaluate design trade‑off for memory acceleration"
  - "re‑calculate CPI with reduced memory operation latency"
---
A faster memory device reduces the latency of both load and store instructions by a factor of 2:
- Load latency: 10 → 5 cycles
- Store latency: 8 → 4 cycles

**Why:** Provided in the exam as an alternative hardware enhancement.

**How to apply:** Use the halved latencies in CPI calculations when this design is chosen.
