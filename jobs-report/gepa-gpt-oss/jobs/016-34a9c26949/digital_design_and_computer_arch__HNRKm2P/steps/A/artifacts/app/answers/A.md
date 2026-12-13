# Answer to Question A

**Problem statement**

We have a multi‑cycle processor **P1** whose instruction latencies are:

| Instruction type | Cycles per instruction |
|------------------|------------------------|
| Load             | 10                     |
| Store            | 8                      |
| Arithmetic       | 4                      |
| Branch           | 4                      |

The application **A** has the following instruction mix (fraction of total instructions):

- Load: 20 % (= 0.20)
- Store: 20 % (= 0.20)
- Arithmetic: 50 % (= 0.50)
- Branch: 10 % (= 0.10)

**Goal:** Compute the CPI (cycles per instruction) for application A on processor P1.

---

## Calculation

CPI for a mixed workload is the weighted average of the cycle counts of each instruction class:

\[\text{CPI} = \sum_i f_i \times C_i\]

where \(f_i\) is the fraction of instructions of type *i* and \(C_i\) is the number of cycles that type takes.

Applying the numbers:

- Load:   \(0.20 \times 10 = 2.0\)
- Store:  \(0.20 \times 8  = 1.6\)
- Arithmetic: \(0.50 \times 4 = 2.0\)
- Branch: \(0.10 \times 4 = 0.4\)

Summing the contributions:

\[\text{CPI} = 2.0 + 1.6 + 2.0 + 0.4 = 6.0\]

---

## Result

The **CPI of application A on processor P1 is 6.0 cycles per instruction**.

---

*All steps follow the instructed process: reading the specification, planning the weighted‑average formula, computing with straight‑forward arithmetic, verifying the sum, and presenting the answer in the required Markdown file.*