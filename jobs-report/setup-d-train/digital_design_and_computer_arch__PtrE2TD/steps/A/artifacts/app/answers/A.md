# Question A — CPI of Application A on Processor P1 (10 points)

## Solution

The **CPI (Cycles Per Instruction)** of a program running on a multi-cycle processor is defined as the **weighted average** of the number of cycles each instruction type takes, where the weights are the fractions (percentages) of each instruction type in the program's instruction mix.

Formally:

$$
\text{CPI} = \sum_{i} f_i \cdot \text{CPI}_i
$$

where $f_i$ is the fraction of instruction type $i$ and $\text{CPI}_i$ is the cycle count for instruction type $i$.

### Given data

| Instruction type | Cycle count ($\text{CPI}_i$) | Fraction ($f_i$) |
|---|---|---|
| Load               | 10                   | 20% = 0.20 |
| Store              | 8                    | 20% = 0.20 |
| Arithmetic         | 4                    | 50% = 0.50 |
| Branch             | 4                    | 10% = 0.10 |

We verify that the fractions sum to 1:

$$
0.20 + 0.20 + 0.50 + 0.10 = 1.00 \quad \checkmark
$$

### Calculation

Applying the formula:

$$
\begin{align*}
\text{CPI} &= f_{\text{load}} \cdot \text{CPI}_{\text{load}}
           + f_{\text{store}} \cdot \text{CPI}_{\text{store}}
           + f_{\text{arith}} \cdot \text{CPI}_{\text{arith}}
           + f_{\text{branch}} \cdot \text{CPI}_{\text{branch}} \\[6pt]
&= 0.20 \times 10 \;+\; 0.20 \times 8 \;+\; 0.50 \times 4 \;+\; 0.10 \times 4 \\[6pt]
&= 2.00 \;+\; 1.60 \;+\; 2.00 \;+\; 0.40 \\[6pt]
&= 6.00
\end{align*}
$$

### Answer

$$
\boxed{\text{CPI} = 6.0}
$$
