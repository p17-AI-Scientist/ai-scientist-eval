# Answer A

**CPI (Cycles Per Instruction) calculation for application $A$ on processor $P_1$**

The CPI for a mixed‑instruction workload is the weighted average of the cycles required for each instruction type:

$$\text{CPI}=\sum_i f_i \times C_i$$

where:
- $f_i$ is the fraction of instructions of type $i$ in the program,
- $C_i$ is the number of cycles required to execute an instruction of type $i$ on the given processor.

### Given data
| Instruction type | Fraction $f_i$ | Cycles per instruction $C_i$ |
|------------------|----------------|------------------------------|
| Load             | $0.20$         | $10$                         |
| Store            | $0.20$         | $8$                          |
| Arithmetic       | $0.50$         | $4$                          |
| Branch           | $0.10$         | $4$                          |

### Compute the contribution of each class
- Load: $0.20 \times 10 = 2.0$
- Store: $0.20 \times 8 = 1.6$
- Arithmetic: $0.50 \times 4 = 2.0$
- Branch: $0.10 \times 4 = 0.4$

### Sum the contributions
$$\text{CPI}=2.0 + 1.6 + 2.0 + 0.4 = 6.0$$

### Result
The CPI of application **$A$** when executed on processor **$P_1$** is **6.0 cycles per instruction**.

---
*All calculations are shown step‑by‑step as required for a written exam.*
