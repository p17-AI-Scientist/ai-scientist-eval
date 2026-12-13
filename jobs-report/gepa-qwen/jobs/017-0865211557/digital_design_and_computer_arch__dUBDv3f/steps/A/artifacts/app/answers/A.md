# Question A — CPI of Application A on Processor P1

## Given

Processor **P1** is a multi-cycle processor with the following per-instruction execution times:

| Instruction type | Cycles per execution |
|------------------|----------------------|
| Load             | 10                   |
| Store            | 8                    |
| Arithmetic       | 4                    |
| Branch           | 4                    |

Instruction mix of application **A**:

| Instruction type | Fraction of total instructions |
|------------------|-------------------------------|
| Load             | 20 % (= 0.20)                 |
| Store            | 20 % (= 0.20)                 |
| Arithmetic       | 50 % (= 0.50)                 |
| Branch           | 10 % (= 0.10)                 |

Check: 0.20 + 0.20 + 0.50 + 0.10 = 1.00 ✓

## Definition

The **CPI** (Cycles Per Instruction) of a program on a given processor is the total number of clock cycles executed divided by the total number of instructions retired:

$$\text{CPI} = \frac{\text{Total cycles}}{\text{Total instructions}}$$

For an instruction mix with known fractions $f_i$ and per-class CPIs (or cycle counts) $c_i$, this simplifies to the weighted average:

$$\text{CPI} = \sum_{i} f_i \times c_i$$

## Calculation

$$\begin{aligned}
\text{CPI} &= f_{\text{load}} \times c_{\text{load}} \\
&\quad + f_{\text{store}} \times c_{\text{store}} \\
&\quad + f_{\text{arithmetic}} \times c_{\text{arithmetic}} \\
&\quad + f_{\text{branch}} \times c_{\text{branch}} \\[6pt]
&= 0.20 \times 10 \;+\; 0.20 \times 8 \;+\; 0.50 \times 4 \;+\; 0.10 \times 4 \\[6pt]
&= 2.0 \;+\; 1.6 \;+\; 2.0 \;+\; 0.4 \\[6pt]
&= 6.0
\end{aligned}$$

## Answer

$$\boxed{\text{CPI} = 6.0}$$
