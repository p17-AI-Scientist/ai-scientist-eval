# Question A: CPI of Application A on Processor P1

## Definition

The **CPI (Cycles Per Instruction)** of an application on a given processor is the weighted average of the CPIs of each instruction class, where the weights are the fractions of those instruction classes in the program's instruction mix.

Formally, for a processor with instruction classes $i \in \{\text{load, store, arithmetic, branch}\}$:

$$\text{CPI} = \sum_{i} f_i \cdot \text{CPI}_i$$

where $f_i$ is the fraction of all instructions belonging to class $i$, and $\text{CPI}_i$ is the number of cycles required to execute one instruction of class $i$.

## Given Data

| Instruction Class | Fraction ($f_i$) | Cycles per Instruction ($\text{CPI}_i$) |
|---|---|---|
| Load | $0.20$ | $10$ |
| Store | $0.20$ | $8$ |
| Arithmetic | $0.50$ | $4$ |
| Branch | $0.10$ | $4$ |

Check: $\sum f_i = 0.20 + 0.20 + 0.50 + 0.10 = 1.00$ (the fractions sum to 1, as required).

## Calculation

$$\begin{aligned}
\text{CPI} &= f_{\text{load}} \cdot \text{CPI}_{\text{load}} + f_{\text{store}} \cdot \text{CPI}_{\text{store}} + f_{\text{arithmetic}} \cdot \text{CPI}_{\text{arithmetic}} + f_{\text{branch}} \cdot \text{CPI}_{\text{branch}} \\[6pt]
&= 0.20 \times 10 + 0.20 \times 8 + 0.50 \times 4 + 0.10 \times 4 \\[6pt]
&= 2.0 + 1.6 + 2.0 + 0.4 \\[6pt]
&= 6.0
\end{aligned}$$

## Result

$$\boxed{\text{CPI} = 6.0}$$
