# Answer B

**CPI (Cycles Per Instruction) calculation for application $A$ on processor $P_{2}$**

The CPI for a mixed‑instruction workload is still the weighted average of the cycles required for each instruction type:

$$\text{CPI}=\sum_i f_i \times C'_i$$

where:
- $f_i$ is the fraction of instructions of type $i$ (same as for $P_{1}$ because the compiler does not change the instruction count),
- $C'_i$ is the *new* number of cycles per instruction of type $i$ on $P_{2}$.

### Effect of the redesign
- The clock frequency is doubled, i.e. the **clock period is halved**, but CPI is defined in *cycles*, not in time, so the change in frequency does **not** affect the CPI value itself.
- Instruction latencies increase as follows:
  - Load: $10 \;\text{cycles} \;\rightarrow\; 10+2 = 12$ cycles
  - Store: $8 \;\text{cycles} \;\rightarrow\; 8+2 = 10$ cycles
  - Arithmetic: $4 \;\text{cycles} \;\rightarrow\; 4+2 = 6$ cycles
  - Branch: $4 \;\text{cycles} \;\rightarrow\; 4+1 = 5$ cycles

Thus the new cycle counts $C'_i$ are:

| Instruction type | Fraction $f_i$ | New cycles $C'_i$ |
|------------------|----------------|-------------------|
| Load             | $0.20$         | $12$              |
| Store            | $0.20$         | $10$              |
| Arithmetic       | $0.50$         | $6$               |
| Branch           | $0.10$         | $5$               |

### Compute the contribution of each class
- Load: $0.20 \times 12 = 2.4$
- Store: $0.20 \times 10 = 2.0$
- Arithmetic: $0.50 \times 6 = 3.0$
- Branch: $0.10 \times 5 = 0.5$

### Sum the contributions
$$\text{CPI}=2.4 + 2.0 + 3.0 + 0.5 = 7.9$$

### Result
The CPI of application **$A$** when executed on processor **$P_{2}$** is **7.9 cycles per instruction**.

*Note*: Although the clock frequency is doubled (half the clock period), the CPI is unchanged by this frequency change; the execution time per instruction would be half of what it would be with the same CPI at the original frequency.

---
*All calculations are shown step‑by‑step as required for a written exam.*