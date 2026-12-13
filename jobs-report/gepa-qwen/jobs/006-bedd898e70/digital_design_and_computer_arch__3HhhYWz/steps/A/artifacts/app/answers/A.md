# Question A: CPI of Application A on Processor P1

## Given

Instruction execution times on processor **P1**:

| Instruction Type | Cycles per Execution |
|---|---|
| Load               | 10                     |
| Store              | 8                      |
| Arithmetic         | 4                      |
| Branch             | 4                      |

Instruction mix of application **A**:

| Instruction Type | Fraction of Total Instructions |
|---|---|
| Load               | 20% = 0.20                   |
| Store              | 20% = 0.20                   |
| Arithmetic         | 50% = 0.50                   |
| Branch             | 10% = 0.10                   |

## Reasoning

The **CPI (Cycles Per Instruction)** is the weighted average of the cycles required per instruction type, where the weights are the fractions of each instruction type in the program's instruction mix.

For a program with instruction mix fractions $f_i$ and per-instruction-cycle counts $c_i$ for each type $i$, the overall CPI is:

$$\text{CPI} = \sum_i f_i \cdot c_i$$

## Calculation

$$\begin{aligned}
\text{CPI} &= (f_{\text{load}} \cdot c_{\text{load}}) + (f_{\text{store}} \cdot c_{\text{store}}) + (f_{\text{arith}} \cdot c_{\text{arith}}) + (f_{\text{branch}} \cdot c_{\text{branch}}) \\
&= (0.20 \times 10) + (0.20 \times 8) + (0.50 \times 4) + (0.10 \times 4) \\
&= 2.0 + 1.6 + 2.0 + 0.4 \\
&= 6.0
\end{aligned}$$

## Answer

The CPI of application A when executing on processor P1 is **6.0**.
