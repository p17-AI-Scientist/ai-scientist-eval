# Answer B

**CPI calculation for application $A$ on processor $P2$**

The CPI (cycles per instruction) of a program on a given processor is the weighted average of the cycles required for each instruction type, using the instruction‑type fractions of the program as weights.

### Given information
| Instruction type | Original cycles on $P1$ | New cycles on $P2$ (increase) | Fraction in program $A$ |
|------------------|------------------------|------------------------------|--------------------------|
| Load             | 10                     | $10 + 2 = 12$                | $f_{\text{load}} = 0.20$ |
| Store            | 8                      | $8 + 2 = 10$                 | $f_{\text{store}} = 0.20$ |
| Arithmetic       | 4                      | $4 + 2 = 6$                  | $f_{\text{arith}} = 0.50$ |
| Branch           | 4                      | $4 + 1 = 5$                  | $f_{\text{branch}} = 0.10$ |

The compiler generates the same number of instructions for $P2$ as for $P1$, so the instruction‑type fractions remain unchanged.

### CPI formula
\[
\text{CPI} = \sum_i f_i \times C_i
\]
where $f_i$ is the fraction of instruction type $i$ and $C_i$ is the number of cycles that type $i$ takes on the processor.

### Compute each contribution
- **Load:** $0.20 \times 12 = 2.4$
- **Store:** $0.20 \times 10 = 2.0$
- **Arithmetic:** $0.50 \times 6 = 3.0$
- **Branch:** $0.10 \times 5 = 0.5$

### Sum the contributions
\[
\text{CPI} = 2.4 + 2.0 + 3.0 + 0.5 = 7.9
\]

Thus, the CPI of application **A** when executed on the new processor **P2** is **7.9 cycles per instruction**.

---
*All steps are shown explicitly, as required for a written exam.*