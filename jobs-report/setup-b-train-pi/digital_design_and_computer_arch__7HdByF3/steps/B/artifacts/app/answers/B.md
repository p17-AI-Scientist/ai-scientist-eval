# Question B: CPI of Application A on Processor P2

## Understanding the Changes

Processor $P2$ is derived from $P1$ with the following modifications:

1. **Clock frequency doubles** — this affects execution *time* (or frequency), but **not** CPI. CPI is a count of clock cycles per instruction, independent of how fast each cycle ticks.
2. **Instruction latencies increase** as follows:

| Instruction Type | $P1$ CPI ($CPI_i^{(1)}$) | Additional Cycles | $P2$ CPI ($CPI_i^{(2)}$) |
|:---:|:---:|:---:|:---:|
| Load | 10 | +2 | 12 |
| Store | 8 | +2 | 10 |
| Arithmetic | 4 | +2 | 6 |
| Branch | 4 | +1 | 5 |

3. **The instruction mix remains unchanged** (same compiler, same program $A$), so the fractions $f_i$ are identical to those in Question A:

| Instruction Type | Fraction ($f_i$) |
|:---:|:---:|
| Load | 0.20 |
| Store | 0.20 |
| Arithmetic | 0.50 |
| Branch | 0.10 |

## Calculation

Using the same CPI formula:

$$
\begin{align*}
CPI_{P2} &= f_{\text{load}} \cdot CPI_{\text{load}}^{(2)} + f_{\text{store}} \cdot CPI_{\text{store}}^{(2)} + f_{\text{arithmetic}} \cdot CPI_{\text{arithmetic}}^{(2)} + f_{\text{branch}} \cdot CPI_{\text{branch}}^{(2)} \\[6pt]
&= 0.20 \times 12 \;+\; 0.20 \times 10 \;+\; 0.50 \times 6 \;+\; 0.10 \times 5 \\[6pt]
&= 2.4 \;+\; 2.0 \;+\; 3.0 \;+\; 0.5 \\[6pt]
&= 7.9
\end{align*}
$$

## Note on Clock Frequency

Doubling the clock frequency does **not** affect the CPI. It halves the clock period, which would reduce the *execution time* for a given CPI and instruction count. However, CPI itself depends only on the number of cycles each instruction requires relative to the instruction mix, not on the speed of the clock.

## Answer

$$
\boxed{CPI_{P2} = 7.9}
$$
