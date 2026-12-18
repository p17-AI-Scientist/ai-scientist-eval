# Question B: CPI of Application A on Processor P2

## Given

Processor $P2$ is a redesign of $P1$ with the following changes:

1. **Clock frequency is doubled** (i.e., clock period is halved).
2. **Instruction latencies increase:**

| Instruction Class | CPI on $P1$ | Additional Cycles on $P2$ | CPI on $P2$ |
|---|---|---|---|
| Load                  | 10            | $+2$              | $12$        |
| Store                 | 8             | $+2$              | $10$        |
| Arithmetic            | 4             | $+2$              | $6$         |
| Branch                | 4             | $+1$              | $5$         |

3. **The same compiler is used**, so the total instruction count and instruction mix for program A are unchanged:

| Instruction Class | Fraction |
|---|---|
| Load      | $0.20$ |
| Store     | $0.20$ |
| Arithmetic| $0.50$ |
| Branch    | $0.10$ |

## Formula

$$\text{CPI} = \sum_{i} f_i \times \text{CPI}_i$$

Note: The clock frequency doubling affects the **cycle time** (and thus execution time), but **CPI** depends only on the number of cycles per instruction of each class and their frequencies. The clock frequency itself does not appear in the CPI formula.

## Calculation

$$\begin{aligned}
\text{CPI}_{P2} &= (f_{\text{load}} \times \text{CPI}_{\text{load}}) + (f_{\text{store}} \times \text{CPI}_{\text{store}}) + (f_{\text{arith}} \times \text{CPI}_{\text{arith}}) + (f_{\text{branch}} \times \text{CPI}_{\text{branch}}) \\[6pt]
&= (0.20 \times 12) + (0.20 \times 10) + (0.50 \times 6) + (0.10 \times 5) \\[6pt]
&= 2.4 + 2.0 + 3.0 + 0.5 \\[6pt]
&= 7.9
\end{aligned}$$

## Verification

The instruction mix fractions sum to $1.0$:

$$0.20 + 0.20 + 0.50 + 0.10 = 1.00$$

## Answer

$$\boxed{\text{CPI}_{P2} = 7.9}$$
