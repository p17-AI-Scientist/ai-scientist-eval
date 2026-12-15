# Question A: CPI of Application A on Processor P1

## Given Data

For processor $P1$, the cycle counts per instruction type are:

| Instruction Type | Cycles per Instruction ($CPI_i$) |
|:---:|:---:|
| Load | 10 |
| Store | 8 |
| Arithmetic | 4 |
| Branch | 4 |

For application $A$, the instruction mix (fraction of total instructions) is:

| Instruction Type | Fraction ($f_i$) |
|:---:|:---:|
| Load | 20% = 0.20 |
| Store | 20% = 0.20 |
| Arithmetic | 50% = 0.50 |
| Branch | 10% = 0.10 |

## Definition

The overall **CPI** (Cycles Per Instruction) is defined as the weighted average of the cycles per instruction for each instruction type:

$$
CPI = \sum_{i} f_i \cdot CPI_i
$$

where $f_i$ is the fraction of instruction type $i$ in the program, and $CPI_i$ is the number of cycles required to execute one instruction of type $i$.

## Calculation

Substituting the given values:

$$
\begin{align*}
CPI &= f_{\text{load}} \cdot CPI_{\text{load}} + f_{\text{store}} \cdot CPI_{\text{store}} + f_{\text{arithmetic}} \cdot CPI_{\text{arithmetic}} + f_{\text{branch}} \cdot CPI_{\text{branch}} \\[6pt]
&= 0.20 \times 10 \;+\; 0.20 \times 8 \;+\; 0.50 \times 4 \;+\; 0.10 \times 4 \\[6pt]
&= 2.0 \;+\; 1.6 \;+\; 2.0 \;+\; 0.4 \\[6pt]
&= 6.0
\end{align*}
$$

## Answer

$$
\boxed{CPI = 6.0}
$$
