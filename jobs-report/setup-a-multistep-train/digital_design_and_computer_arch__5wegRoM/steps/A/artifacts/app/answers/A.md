**Answer (A.md)**  

---

### CPI Calculation for Application A on Processor P1  

The CPI (cycles per instruction) of a program on a given processor is the weighted average of the number of clock cycles required by each instruction type, where the weights are the fractions of those instruction types in the program.

\[
\text{CPI} = \sum_{i} \bigl(\text{fraction}_i \times \text{cycles}_i\bigr)
\]

| Instruction type | Fraction in A | Cycles per instruction on P1 | Contribution to CPI |
|------------------|---------------|------------------------------|----------------------|
| Load             | \(0.20\)      | \(10\)                       | \(0.20 \times 10 = 2.0\) |
| Store            | \(0.20\)      | \(8\)                        | \(0.20 \times 8 = 1.6\) |
| Arithmetic       | \(0.50\)      | \(4\)                        | \(0.50 \times 4 = 2.0\) |
| Branch           | \(0.10\)      | \(4\)                        | \(0.10 \times 4 = 0.4\) |

Summing the contributions:

\[
\text{CPI} = 2.0 + 1.6 + 2.0 + 0.4 = 6.0
\]

---

## Result  

\[
\boxed{\text{CPI}_{A\text{ on }P1} = 6.0}
\]

Thus, on processor P1 the application executes on average **six clock cycles per instruction**.
