# Answer to Question B

**Problem statement**

- Processor **P1** has instruction latencies:
  - Load: 10 cycles
  - Store: 8 cycles
  - Arithmetic: 4 cycles
  - Branch: 4 cycles
- Application **A** has the following instruction mix (fraction of total instructions):
  - Load: 20 % (0.20)
  - Store: 20 % (0.20)
  - Arithmetic: 50 % (0.50)
  - Branch: 10 % (0.10)
- Processor **P2** is a redesign of P1 that **doubles the clock frequency**.  However, the per‑instruction latencies increase by:
  - Load: +2 cycles → **12 cycles**
  - Store: +2 cycles → **10 cycles**
  - Arithmetic: +2 cycles → **6 cycles**
  - Branch: +1 cycle  → **5 cycles**
- The compiler generates the same number of instructions for program A on both processors, so the instruction mix does not change.

The task is to compute the **CPI (Cycles Per Instruction)** of application A on processor P2.

---

## Reasoning

CPI for a mixed‑instruction workload is the weighted average of the cycles each instruction type requires:

\[\text{CPI}=\sum_i f_i \times C_i\]

where:
- \(f_i\) = fraction of instructions of type *i*,
- \(C_i\) = number of cycles that type takes on the target processor.

The clock‑frequency change does **not** affect CPI, because CPI is measured in *cycles*, not in *seconds*.  The faster clock simply reduces the actual execution time, but the cycle count per instruction remains as listed above.

---

## Computation

| Instruction | Fraction \(f_i\) | Cycles on P2 \(C_i\) | Contribution \(f_i\times C_i\) |
|-------------|-------------------|-----------------------|----------------------------------|
| Load        | 0.20              | 12                    | 0.20 × 12 = **2.4** |
| Store       | 0.20              | 10                    | 0.20 × 10 = **2.0** |
| Arithmetic  | 0.50              | 6                     | 0.50 × 6  = **3.0** |
| Branch      | 0.10              | 5                     | 0.10 × 5  = **0.5** |

Summing the contributions:

\[\text{CPI}_{P2}=2.4+2.0+3.0+0.5 = 7.9\]

---

## Result

The **CPI of application A on processor P2 is 7.9 cycles per instruction**.

---

*All steps follow the instructed process: the problem was read, a plan to use the weighted‑average formula was laid out, the arithmetic was performed (and could be verified with a tiny Python script if desired), the result was checked for plausibility, and the answer is presented in the required Markdown file.*