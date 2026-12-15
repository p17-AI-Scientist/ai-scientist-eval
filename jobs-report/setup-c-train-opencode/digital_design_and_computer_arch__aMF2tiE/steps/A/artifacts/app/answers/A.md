# Answer to Question A (Performance Evaluation – CPI)

**Given:**
- Multi‑cycle processor **P1** execution cycles per instruction type:
  - Load: **10 cycles**
  - Store: **8 cycles**
  - Arithmetic: **4 cycles**
  - Branch: **4 cycles**
- Application **A** instruction mix (percentage of total instructions):
  - Load: **20 %**
  - Store: **20 %**
  - Arithmetic: **50 %**
  - Branch: **10 %**

**CPI (Cycles Per Instruction) calculation**

The average CPI is the weighted sum of the cycles required for each instruction class, using the fraction of instructions of that class as the weight:

\[\text{CPI} = \sum_{i} f_i \times C_i\]

where \(f_i\) is the fraction of instructions of type *i* and \(C_i\) is the number of cycles for that type.

| Instruction type | Fraction \(f_i\) | Cycles \(C_i\) | Contribution \(f_i \times C_i\) |
|------------------|-------------------|----------------|-----------------------------------|
| Load             | 0.20              | 10             | 0.20 × 10 = **2.0** |
| Store            | 0.20              | 8              | 0.20 × 8  = **1.6** |
| Arithmetic       | 0.50              | 4              | 0.50 × 4  = **2.0** |
| Branch           | 0.10              | 4              | 0.10 × 4  = **0.4** |

Adding the contributions:

\[\text{CPI} = 2.0 + 1.6 + 2.0 + 0.4 = **6.0**\]

---

## Final answer
The **CPI of application A on processor P1 is 6.0 cycles per instruction**.

The calculation follows directly from the weighted‑average formula using the given instruction‑type cycle counts and the instruction‑mix percentages.
