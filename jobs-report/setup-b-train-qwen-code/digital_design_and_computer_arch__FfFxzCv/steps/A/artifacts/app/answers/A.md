# Question A: CPI of Application A on Processor P1

## Given

Processor $P1$ is a multi-cycle processor with the following instruction class timings (in cycles) and instruction mix:

| Instruction Class | Cycles per Instruction | Fraction of Total Instructions |
|---|---|---|
| Load                  | 10              | 20% ($0.20$)     |
| Store                 | 8               | 20% ($0.20$)     |
| Arithmetic            | 4               | 50% ($0.50$)     |
| Branch                | 4               | 10% ($0.10$)     |

## Formula

The average CPI (Cycles Per Instruction) of a program is the weighted sum of the CPI of each instruction class, where the weights are the fractions of each class in the program's instruction mix:

$$\text{CPI} = \sum_{i} f_i \times \text{CPI}_i$$

where $f_i$ is the fraction of instruction class $i$ and $\text{CPI}_i$ is the number of cycles required by one instruction of class $i$.

## Calculation

Substituting the given values:

$$\begin{aligned}
\text{CPI} &= (f_{\text{load}} \times \text{CPI}_{\text{load}}) + (f_{\text{store}} \times \text{CPI}_{\text{store}}) + (f_{\text{arith}} \times \text{CPI}_{\text{arith}}) + (f_{\text{branch}} \times \text{CPI}_{\text{branch}}) \\[6pt]
&= (0.20 \times 10) + (0.20 \times 8) + (0.50 \times 4) + (0.10 \times 4) \\[6pt]
&= 2.0 + 1.6 + 2.0 + 0.4 \\[6pt]
&= 6.0
\end{aligned}$$

## Verification

The instruction mix fractions sum to $1.0$:

$$0.20 + 0.20 + 0.50 + 0.10 = 1.00$$

This confirms the fractions form a valid probability distribution.

## Answer

$$\boxed{\text{CPI} = 6.0}$$
