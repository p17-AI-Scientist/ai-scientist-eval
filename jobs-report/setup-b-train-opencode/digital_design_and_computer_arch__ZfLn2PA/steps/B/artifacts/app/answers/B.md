# Solution to Question B: CPI of Application $A$ on Processor $P2$

## Given Data

Processor $P1$ baseline latencies:

| Instruction Type | CPI on $P1$ |
|:---:|:---:|
| Load    | 10 |
| Store   |  8 |
| Arithmetic | 4 |
| Branch  |  4 |

Instruction mix (same for both $P1$ and $P2$, since the compiler is unchanged):

| Instruction Type | Fraction $f_i$ |
|:---:|:---:|
| Load    | $0.20$ |
| Store   | $0.20$ |
| Arithmetic | $0.50$ |
| Branch  | $0.10$ |

## $P2$ Parameter Changes

The new processor $P2$ has:
1. **Double clock frequency** — This halves the clock period. It affects **execution time** (via $\text{Time} = \text{CPI} \times \text{IC} \times \text{Clock Cycle Time}$), but **does not affect CPI**. CPI is measured in *cycles*, not in seconds.
2. **Increased instruction latencies** (cycles per instruction):

| Instruction Type | CPI on $P1$ | Additional Cycles | CPI on $P2$ |
|:---:|:---:|:---:|:---:|
| Load    | 10 | $+2$ | $12$ |
| Store   |  8 | $+2$ | $10$ |
| Arithmetic | 4 | $+2$ | $6$ |
| Branch  |  4 | $+1$ | $5$ |

> **Key observation:** CPI is a count of *cycles per instruction*, independent of the clock frequency. Doubling the clock frequency does not change CPI; it changes the *clock cycle time*, which affects execution time, not CPI.

## Calculation

The CPI of application $A$ on $P2$ is the weighted sum of the new per-instruction cycle counts:

$$
\begin{aligned}
\text{CPI}_{P2} &= (f_{\text{load}} \cdot \text{CPI}_{P2,\text{load}}) + (f_{\text{store}} \cdot \text{CPI}_{P2,\text{store}}) + (f_{\text{arith}} \cdot \text{CPI}_{P2,\text{arith}}) + (f_{\text{branch}} \cdot \text{CPI}_{P2,\text{branch}}) \\[6pt]
&= (0.20 \times 12) + (0.20 \times 10) + (0.50 \times 6) + (0.10 \times 5) \\[6pt]
&= 2.4 + 2.0 + 3.0 + 0.5 \\[6pt]
&= \boxed{7.9}
\end{aligned}
$$

## Conclusion

The average CPI of application $A$ when executing on processor $P2$ is **7.9 cycles per instruction**.

Note that the CPI increases from 6.0 on $P1$ to 7.9 on $P2$ because each instruction type requires more cycles. The doubled clock frequency partially offsets this increase at the execution-time level, but the CPI itself is unaffected by clock frequency.
