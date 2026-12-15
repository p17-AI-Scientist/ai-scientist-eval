# Answer to Question B (Performance Evaluation – CPI for P2)

**Given:**
- Original processor **P1** cycle counts per instruction type:
  - Load: 10 cycles
  - Store: 8 cycles
  - Arithmetic: 4 cycles
  - Branch: 4 cycles
- New processor **P2** doubles the clock frequency **but** the latencies (in cycles) change as follows:
  - Load latency **+2 cycles** → 10 + 2 = **12 cycles**
  - Store latency **+2 cycles** → 8 + 2 = **10 cycles**
  - Arithmetic latency **+2 cycles** → 4 + 2 = **6 cycles**
  - Branch latency **+1 cycle**  → 4 + 1 = **5 cycles**
- Application **A** instruction mix (same as for P1):
  - Load: 20 % (0.20)
  - Store: 20 % (0.20)
  - Arithmetic: 50 % (0.50)
  - Branch: 10 % (0.10)

**CPI calculation for P2**

The average CPI is the weighted sum of the cycles required for each instruction class, using the fraction of instructions of that class as the weight:

\[\text{CPI}_{P2} = \sum_{i} f_i \times C_i^{\prime}\]

where \(f_i\) is the instruction‑type fraction and \(C_i^{\prime}\) is the new cycle count for that type on P2.

| Instruction type | Fraction \(f_i\) | New cycles \(C_i^{\prime}\) | Contribution \(f_i \times C_i^{\prime}\) |
|------------------|-------------------|-----------------------------|-----------------------------------|
| Load             | 0.20              | 12                          | 0.20 × 12 = **2.4** |
| Store            | 0.20              | 10                          | 0.20 × 10 = **2.0** |
| Arithmetic       | 0.50              | 6                           | 0.50 × 6  = **3.0** |
| Branch           | 0.10              | 5                           | 0.10 × 5  = **0.5** |

Summing the contributions:

\[\text{CPI}_{P2} = 2.4 + 2.0 + 3.0 + 0.5 = **7.9**\]

**Note on clock frequency:**
The CPI metric expresses *cycles per instruction* and is therefore independent of the clock frequency. Doubling the clock frequency improves overall execution time (through a lower clock period) but does not alter the CPI value.

---

## Final answer
The **CPI of application A on processor P2 is 7.9 cycles per instruction**.
