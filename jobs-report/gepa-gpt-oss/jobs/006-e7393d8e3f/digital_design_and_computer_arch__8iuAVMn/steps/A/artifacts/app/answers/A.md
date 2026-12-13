# Question A – CPI Calculation

**Processor description (P1)**
- Load instruction latency: **10 cycles**
- Store instruction latency: **8 cycles**
- Arithmetic instruction latency: **4 cycles**
- Branch instruction latency: **4 cycles**

**Application A instruction mix**
| Instruction type | Fraction of total instructions |
|------------------|---------------------------------|
| Load             | 20 %  (0.20)                     |
| Store            | 20 %  (0.20)                     |
| Arithmetic       | 50 %  (0.50)                     |
| Branch           | 10 %  (0.10)                     |

### CPI (Cycles Per Instruction) derivation
The CPI for an application on a given processor is the weighted average of the cycle counts of each instruction class, using the instruction‑type fractions as weights:

$$\text{CPI} = \sum_{i}\! f_i \times C_i$$

where *f₁* is the fraction of type *i* instructions and *Cᵢ* is the cycle count for that type.

Plugging in the numbers for **Application A** on **P1**:

\[
\begin{aligned}
\text{CPI} &= 0.20 \times 10   \;\text{(load)} \\
           &\quad + 0.20 \times 8   \;\text{(store)} \\
           &\quad + 0.50 \times 4   \;\text{(arithmetic)} \\
           &\quad + 0.10 \times 4   \;\text{(branch)} \\
           &= 2.0 + 1.6 + 2.0 + 0.4 \\
           &= 6.0
\end{aligned}
\]

### Result
The **CPI of application A on processor P1 is 6.0 cycles per instruction**.

This value reflects the fact that the relatively expensive load (10 cycles) and store (8 cycles) instructions, although each only 20 % of the mix, raise the average considerably above the 4‑cycle baseline of the arithmetic and branch instructions.
