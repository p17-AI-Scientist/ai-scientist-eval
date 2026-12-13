# Solution to Question A: CPI of Application $A$ on Processor $P1$

## Given Data

The multi-cycle processor $P1$ has the following instruction execution times (in cycles):

| Instruction Type | Cycles per Execution | Fraction of Total Instructions |
|:---:|:---:|:---:|
| Load    | 10 | $0.20$ (20%) |
| Store   |  8 | $0.20$ (20%) |
| Arithmetic | 4 | $0.50$ (50%) |
| Branch  |  4 | $0.10$ (10%) |

Verification: $0.20 + 0.20 + 0.50 + 0.10 = 1.00$ — the fractions sum to $1$, as required.

## Formula

The **average Cycles Per Instruction (CPI)** for an application is defined as the weighted sum of the CPI of each instruction type, where the weights are the fractions of total instructions of that type:

$$
\text{CPI} = \sum_{i} f_i \cdot \text{CPI}_i
$$

where:
- $f_i$ is the fraction of instructions of type $i$ in the program.
- $\text{CPI}_i$ is the number of cycles required to execute one instruction of type $i$.

## Calculation

$$
\begin{aligned}
\text{CPI} &= (f_{\text{load}} \cdot \text{CPI}_{\text{load}}) + (f_{\text{store}} \cdot \text{CPI}_{\text{store}}) + (f_{\text{arith}} \cdot \text{CPI}_{\text{arith}}) + (f_{\text{branch}} \cdot \text{CPI}_{\text{branch}}) \\[6pt]
&= (0.20 \times 10) + (0.20 \times 8) + (0.50 \times 4) + (0.10 \times 4) \\[6pt]
&= 2.0 + 1.6 + 2.0 + 0.4 \\[6pt]
&= \boxed{6.0}
\end{aligned}
$$

## Conclusion

The average CPI of application $A$ when executing on processor $P1$ is **6.0 cycles per instruction**.
