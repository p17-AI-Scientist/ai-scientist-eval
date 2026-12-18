# Answer A

**CPI calculation for application $A$ on processor $P1$**

The CPI (cycles per instruction) of a program on a given processor is the weighted average of the cycles required for each instruction type, where the weights are the fractions of each instruction type in the program.

Given:
- Load instructions: 10 cycles, fraction $f_{\text{load}} = 0.20$.
- Store instructions: 8 cycles, fraction $f_{\text{store}} = 0.20$.
- Arithmetic instructions: 4 cycles, fraction $f_{\text{arith}} = 0.50$.
- Branch instructions: 4 cycles, fraction $f_{\text{branch}} = 0.10$.

The CPI is therefore:
\[
\text{CPI} = \sum_i f_i \times C_i =
0.20 \times 10 \; +\; 0.20 \times 8 \; +\; 0.50 \times 4 \; +\; 0.10 \times 4.
\]

Compute each term:
- Load: $0.20 \times 10 = 2.0$
- Store: $0.20 \times 8 = 1.6$
- Arithmetic: $0.50 \times 4 = 2.0$
- Branch: $0.10 \times 4 = 0.4$

Summing these contributions gives:
\[
\text{CPI} = 2.0 + 1.6 + 2.0 + 0.4 = 6.0.
\]

Thus the CPI of application **A** on processor **P1** is **6.0 cycles per instruction**.

---
*All steps are shown explicitly as required for a written exam.*